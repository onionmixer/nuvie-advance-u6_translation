#!/usr/bin/env python3
"""Publish translated/<Page>.wiki to the wiki, one page at a time, slowly.
A page is written only if its live text still equals source/wiki_raw/<Page>.wiki (nobody edited it since the snapshot).
Pages whose live text already equals translated/ are skipped, so the run can be resumed.
With --base DIR the live text must equal DIR/<Page>.wiki instead (a copy of what was published last), for republishing a corrected page.
Password comes from the environment variable WIKI_PW (never stored).
usage: WIKI_PW=... python3 -I tools/wiki_publish.py <root> <user> [--interval 12] [--pages A,B | --all] [--dry] [--base DIR]
       python3 -I tools/wiki_publish.py <root> - --verify       (no login: compare live text with translated/)
"""
import http.cookiejar, json, os, sys, time, urllib.parse, urllib.request
API = 'http://u6script.onionmixer.net/wiki/api.php'
SUMMARY = '한국어 번역 추가'
root, user = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
def opt(name, default=None):
    return args[args.index(name) + 1] if name in args else default
base = opt('--base', 'source/wiki_raw')
interval = max(10.0, float(opt('--interval', '12')))
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
op.addheaders = [('User-Agent', 'wiki-publish/1.0')]
def api(**p):
    p['format'] = 'json'; p['formatversion'] = '2'
    return json.load(op.open(API, urllib.parse.urlencode(p).encode(), timeout=120))
def rd(sub, name):
    fn = os.path.join(root, sub, name + '.wiki')
    return open(fn, encoding='utf-8').read() if os.path.exists(fn) else None
def title(name):
    return urllib.parse.unquote(name).replace('_', ' ')
def live(name):
    d = api(action='query', prop='revisions', rvprop='content|ids|timestamp', rvslots='main', titles=title(name))
    p = d['query']['pages'][0]
    if 'revisions' not in p: return None, None
    r = p['revisions'][0]
    return r['slots']['main']['content'], r['revid']
def eq(a, b):
    return a is not None and b is not None and a.rstrip() == b.rstrip()
allp = [l.strip() for l in open(os.path.join(root, 'source', 'pages.txt'), encoding='utf-8') if l.strip()]
pages = opt('--pages').split(',') if '--pages' in args else allp
if '--verify' in args:
    n = {'same': 0, 'raw': 0, 'other': 0}; bad = []
    for name in pages:
        lv, rev = live(name)
        k = 'same' if eq(lv, rd('translated', name)) else 'raw' if eq(lv, rd('source/wiki_raw', name)) else 'other'
        n[k] += 1
        if k != 'same': bad.append(name + ':' + k)
        time.sleep(0.5)
    print('verify', len(pages), n); print(bad)
    sys.exit(0)
tok = api(action='query', meta='tokens', type='login')['query']['tokens']['logintoken']
r = api(action='clientlogin', username=user, password=os.environ['WIKI_PW'], logintoken=tok, loginreturnurl='http://u6script.onionmixer.net/')['clientlogin']
if r['status'] == 'UI' and any('skipReset' in q['id'] for q in r.get('requests', [])):
    tok = api(action='query', meta='tokens', type='login')['query']['tokens']['logintoken']
    r = api(action='clientlogin', logincontinue='1', skipReset='1', logintoken=tok)['clientlogin']
if r['status'] != 'PASS':
    print('login failed:', r.get('status'), r.get('message')); sys.exit(2)
csrf = api(action='query', meta='tokens')['query']['tokens']['csrftoken']
log = open(os.path.join(root, 'reports', 'wiki-publish-log.tsv'), 'a', encoding='utf-8')
cnt = {}
def note(name, res, old='', new=''):
    cnt[res] = cnt.get(res, 0) + 1
    line = '\t'.join([time.strftime('%Y-%m-%dT%H:%M:%S'), name, res, str(old), str(new)])
    log.write(line + '\n'); log.flush(); print(line, flush=True)
for name in pages:
    new, raw = rd('translated', name), rd(base, name)
    if new is None or raw is None: note(name, 'nofile'); continue
    if eq(new, raw): note(name, 'unchanged-skip'); continue
    lv, rev = live(name)
    if eq(lv, new): note(name, 'already', rev, rev); time.sleep(1); continue
    if not eq(lv, raw): note(name, 'LIVE-DIFFERS-skip', rev); time.sleep(1); continue
    if '--dry' in args: note(name, 'dry', rev); time.sleep(1); continue
    e = api(action='edit', title=title(name), text=new, summary=SUMMARY, baserevid=str(rev), nocreate='1', **{'assert': 'user'}, token=csrf)
    ed = e.get('edit', {})
    if ed.get('result') != 'Success':
        note(name, 'FAILED', rev); print(json.dumps(e, ensure_ascii=False)[:600]); break
    note(name, 'ok', ed.get('oldrevid', rev), ed.get('newrevid', ''))
    time.sleep(interval)
api(action='logout', token=csrf)
print('done', cnt)
