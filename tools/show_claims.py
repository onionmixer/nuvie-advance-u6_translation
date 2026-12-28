"""codex 지적 표의 '파일:줄' 을 원문에서 뽑아 영어/한국어 짝을 보여 준다. 사용: show_claims.py parsed review.md [...]"""
import sys, os, re, json
S = re.compile(r'<span style="color:(?:red|blue)">|</span>')
P = sys.argv[1]
for f in sys.argv[2:]:
    for m in re.finditer(r'^\| (\w+)\.wiki:(\d+) \|', open(f, encoding='utf-8').read(), re.M):
        page, n = m.group(1), int(m.group(2))
        L = {r['n']: r for r in json.load(open(os.path.join(P, page + '.json'), encoding='utf-8'))['lines']}
        r = L.get(n)
        if not r: print(page, n, 'NO SUCH LINE'); continue
        en = L[r['pair_of']] if 'pair_of' in r else (r if r.get('lang') == 'en' else None)
        ko = r if r.get('lang') == 'ko' else (L[r['pair']] if 'pair' in r else None)
        print('%s:%d\n  EN %s\n  KO %s' % (page, n, S.sub('', en['raw']).strip() if en else '-', S.sub('', ko['raw']).strip() if ko else '-'))
