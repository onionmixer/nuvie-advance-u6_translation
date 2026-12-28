#!/usr/bin/env python3
"""Create the pages of a set (--set engine | story) of work/wiki_new/ on the wiki, then link them from the main page. New pages are not written like changed ones
(wiki_publish.py): there is no base revision, so the edit goes with createonly (the wiki refuses it if the page has come to exist meanwhile).
A page that exists: the same text is taken as done (the run can be resumed), another text stops the run. The main page is changed last, only when
the pages are there, only from the revision given (baserevid, nocreate). Any refusal (a captcha, a blacklist, a conflict) stops the run.
usage: python3 -I tools/wiki_create.py <root> - --set story --dry          (no login, writes nothing)
       WIKI_PW=... python3 -I tools/wiki_create.py <root> <user> --set story"""
import hashlib, http.cookiejar, json, os, sys, time, urllib.parse, urllib.request
SITE = 'http://u6script.onionmixer.net/'; API = SITE + 'wiki/api.php'
MAIN, INTERVAL = 'Ultima6 main', 12
ENGINE = [('Ultima6 Engine Texts', 'Engine Texts (엔진 메시지)'), ('Ultima6 Item Names', 'Item Names (물건, 지형, 생물 이름)')]
STORY = [('Ultima6 Books', 'Books (책과 표지판)'), ('Ultima6 Spells', 'Spells (주문)'), ('Ultima6 Story', 'Story (시작과 끝 장면)')]
SET = sys.argv[sys.argv.index('--set') + 1]
PAGES, MAINREV, WHAT = {'engine': (ENGINE, 741, '엔진 메시지와 이름'), 'story': (STORY, 5828, '책, 주문, 시작과 끝 장면')}[SET]
root, user = sys.argv[1], sys.argv[2]; dry = '--dry' in sys.argv
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
op.addheaders = [('User-Agent', 'wiki-publish/1.0')]
def api(**p):
    p.update(format='json', formatversion='2')
    return json.load(op.open(API, urllib.parse.urlencode(p).encode(), timeout=120))
def live(t):
    p = api(action='query', prop='revisions', rvprop='content|ids', rvslots='main', titles=t)['query']['pages'][0]
    if p.get('missing'): return None, None
    return p['revisions'][0]['slots']['main']['content'], p['revisions'][0]['revid']
def stop(*a): print('STOP', *a); sys.exit(1)
def note(*a):
    line = '\t'.join([time.strftime('%Y-%m-%dT%H:%M:%S')] + [str(x) for x in a]); print(line, flush=True)
    if not dry: open(os.path.join(root, 'reports', 'wiki-publish-log.tsv'), 'a', encoding='utf-8').write(line + '\n')
def put(t, text, **kw):
    r = api(action='edit', title=t, text=text, md5=hashlib.md5(text.encode()).hexdigest(), token=csrf, **{'assert': 'user'}, **kw)
    if r.get('edit', {}).get('result') != 'Success': stop(t, json.dumps(r, ensure_ascii=False)[:600])
    lv, rev = live(t)
    if lv != text: stop(t, 'saved, but reads back different; revision', rev)
    return rev
# everything is looked at before anything is written
new = {t: open(os.path.join(root, 'work/wiki_new', t.replace(' ', '_') + '.wiki'), encoding='utf-8').read().rstrip() for t, _ in PAGES}
todo = []
for t, _ in PAGES:
    lv, rev = live(t)
    if lv is None: todo.append(t)
    elif lv != new[t]: stop(t, 'exists with another text, revision', rev)
    print(t, 'to create' if lv is None else 'already there', len(new[t].encode()), 'bytes')
old, rev = live(MAIN)
links = lambda ps: ''.join('* [[%s|%s]]\n' % p for p in ps)
if SET == 'engine': sec, mark = '==게임 메시지와 이름==\n\n' + links(PAGES) + '\n\n\n', '==관련사이트=='      # (a new section before the next one)
else: sec, mark = links(PAGES), '\n\n\n==관련사이트=='                                              # (more lines at the end of that section)
if SET == 'story' and links(ENGINE) + mark not in old and sec not in old: stop(MAIN, 'the section of the names is not as it was left')
if sec in old: main = None; print(MAIN, 'already linked')
else:
    if rev != MAINREV: stop(MAIN, 'changed meanwhile, revision', rev)
    if old.count(mark) != 1: stop(MAIN, 'no single place for the section')
    main = old.replace(mark, sec + mark)
    if main.replace(sec, '') != old: stop(MAIN, 'more than the section would change')
    i = main.index(sec); print(MAIN, 'revision', rev, '- the new part in its place:'); print(main[i - 60:i + len(sec) + 20])
if dry: print('dry: nothing written'); sys.exit(0)
tok = api(action='query', meta='tokens', type='login')['query']['tokens']['logintoken']
r = api(action='clientlogin', username=user, password=os.environ['WIKI_PW'], logintoken=tok, loginreturnurl=SITE)['clientlogin']
if r['status'] == 'UI' and any('skipReset' in q['id'] for q in r.get('requests', [])):
    tok = api(action='query', meta='tokens', type='login')['query']['tokens']['logintoken']
    r = api(action='clientlogin', logincontinue='1', skipReset='1', logintoken=tok)['clientlogin']
if r['status'] != 'PASS': stop('login', r.get('status'), r.get('message'))
rights = api(action='query', meta='userinfo', uiprop='rights')['query']['userinfo']['rights']
if not {'edit', 'createpage'} <= set(rights): stop('the account may not create pages')
csrf = api(action='query', meta='tokens')['query']['tokens']['csrftoken']
for t in todo:
    note(t.replace(' ', '_'), 'created', '', put(t, new[t], createonly='1', summary=WHAT + '의 한국어 번역 새 쪽')); time.sleep(INTERVAL)
if main: note(MAIN.replace(' ', '_'), 'ok', rev, put(MAIN, main, nocreate='1', baserevid=str(rev), summary=WHAT + ' 쪽 링크 추가'))
api(action='logout', token=csrf)
print('done')
