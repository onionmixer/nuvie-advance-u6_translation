"""초안(drafts/<Page>.txt)과 원문으로 translated/<Page>.wiki 를 조립하고 점검한다.
사용: build_page.py parsed drafts translated Page [Page...]"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import u6lib as U
here = os.path.dirname(os.path.abspath(__file__))
hdr = json.load(open(os.path.join(here, '..', 'glossary', 'headers.json'), encoding='utf-8'))
parsed, drafts, outdir = sys.argv[1:4]
import urllib.parse
NAMES = {}
for ln in open(os.path.join(here, '..', 'glossary', 'names.tsv'), encoding='utf-8').read().split('\n')[1:]:
    if ln.strip(): a = ln.split('\t'); NAMES[a[0]] = a[1]
os.makedirs(outdir, exist_ok=True)
total_err = 0
for page in sys.argv[4:]:
    L = U.load(parsed, page); kws = U.page_keywords(L)
    tr, skip, title = U.read_draft(os.path.join(drafts, page + '.txt'))
    title = title or NAMES.get(urllib.parse.unquote(page))
    err = []; warn = []; info = []; out = []; used = set()
    nums = {r['n'] for r in L}
    intro = set(); sec = None
    for r in L:
        if r['kind'] == 'section': sec = r['raw'].strip('= ').lower()
        elif sec == 'introduction':
            # 대화 절이 따로 없는 쪽(Lazeena): 첫 대사나 머리말부터는 Introduction 이 아니다
            if r['kind'] in ('kw_header', 'cond_header') or r['raw'].lstrip().startswith('"'): sec = None
            else: intro.add(r['n'])
    first_section = min([r['n'] for r in L if r['kind'] == 'section'] or [0])
    conv = min([r['n'] for r in L if r['kind'] == 'section' and 'introduction' not in r['raw'].lower()] or [10**9])
    has_intro_sec = any(r['kind'] == 'section' and 'introduction' in r['raw'].lower() for r in L)
    for n in tr:
        if n not in nums: err.append('draft line %d does not exist' % n)
    for r in L:
        raw = r['raw']; n = r['n']
        if r['kind'] == 'title':
            if title and not U.HAN.search(raw):
                name = raw.strip().strip('=').strip().strip("'")
                raw = "=='''%s'''<br><br>'''%s'''==" % (name, title)
            elif not U.HAN.search(raw): err.append('no korean title')
            out.append(raw); continue
        if not U.needs_ko(r):
            if n in tr: err.append('line %d has a draft but needs none (%s)' % (n, r['kind']))
            out.append(raw); continue
        if r['kind'] in U.CONTENT:
            is_intro = n in intro
            new = raw if is_intro else U.mark_red(raw, kws, skip.get(n, ()))
            if U.strip_red(new) != raw: err.append('line %d: red marking changed the source' % n)
            out.append(new)
            if n not in tr: err.append('line %d: no translation: %s' % (n, raw[:50])); continue
            ko = re.sub(r'[{}]', '', tr[n]) if is_intro else U.blue(tr[n]); used.add(n)
            pe = sorted(x.lower() for x in U.PH.findall(raw)); pk = U.PH.findall(ko)
            if len(pe) != len(pk): err.append('line %d: placeholder count %s vs %s' % (n, pe, pk))
            if raw.count('#') != ko.count('#'): err.append('line %d: # count' % n)
            for mark in ('@', '*'):
                if (mark in raw) != (mark in ko) and not (mark == '*' and "'''" in raw): warn.append('line %d: %s mark differs' % (n, mark))
            if U.RED_O in new and U.BLUE_O not in ko: warn.append('line %d: red without blue: %s' % (n, re.findall(re.escape(U.RED_O) + '(.*?)<', new)))
            if U.RED_O not in new and U.BLUE_O in ko: warn.append('line %d: blue without red' % n)
            if raw.count('"') % 2 != ko.count('"') % 2: warn.append('line %d: quote parity differs' % n)
            if re.search(r'[A-Za-z]{4,}', re.sub(r'<[^>]*>|\'[A-Za-z ]+\'', '', ko)): warn.append('line %d: latin text left: %s' % (n, ko[:60]))
            if not U.HAN.search(ko) and not U.PH.search(ko): warn.append('line %d: no hangul' % n)
            out.append(''); out.append(ko)
        else:
            out.append(raw)
            c = re.search(r"'''(.+?)'''", raw).group(1)
            if n in tr: ko = tr[n]; used.add(n)
            elif r['kind'] == 'cond_header' and c in hdr['cond_headers']: ko = hdr['cond_headers'][c]
            elif r['kind'] == 'kw_header' and all(k in hdr['fixed_keywords'] for k in r['keywords']): ko = ','.join(hdr['fixed_keywords'][k] for k in r['keywords'])
            else: err.append('line %d: no header translation: %s' % (n, c)); continue
            out.append(''); out.append("'''%s''' :" % ko)
    # 한국어 머리말 낱말이 본문 파랑에 있는지(경고)
    text = '\n'.join(out)
    blues = set(re.findall(re.escape(U.BLUE_O) + '(.*?)' + re.escape(U.SPAN_C), text))
    for r in L:
        if r['kind'] == 'kw_header' and r['n'] in tr:
            for w in tr[r['n']].split(','):
                w = w.strip()
                if w and w not in blues and w not in hdr['fixed_keywords'].values(): info.append('%d:%s' % (r['n'], w))
    # 원문 보존: 한국어 줄과 그 앞 빈 줄을 빼고 빨강을 걷으면 원문과 같아야 한다
    open(os.path.join(outdir, page + '.wiki'), 'w', encoding='utf-8', newline='').write(text)
    print('==', page, 'lines', len(L), 'translated', len(used), 'errors', len(err), 'warnings', len(warn))
    for e in err: print('  E', e)
    for w in warn: print('  W', w)
    if info: print('  I header words never shown in blue (본문에 안 나오는 입력어면 정상):', ' '.join(info))
    total_err += len(err)
sys.exit(1 if total_err else 0)
