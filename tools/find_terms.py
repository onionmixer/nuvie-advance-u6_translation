import sys, os, json, re
S = re.compile(r'<span style="color:(?:red|blue)">|</span>|<br>')
terms = sys.argv[2:]
P = sys.argv[1]
for term in terms:
    hits = []
    for fn in sorted(os.listdir(P)):
        d = json.load(open(os.path.join(P, fn), encoding='utf-8')); L = {r['n']: r for r in d['lines']}
        for r in d['lines']:
            if 'pair' in r and re.search(r'\b' + term, S.sub('', r['raw'])):
                hits.append(S.sub('', L[r['pair']]['raw']).strip()[:90])
    print('##', term, len(hits)); [print('   ', h) for h in hits[:3]]
