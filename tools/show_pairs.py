import sys, json, re
S = re.compile(r'<span style="color:(?:red|blue)">|</span>|<br>')
d = json.load(open(sys.argv[1], encoding='utf-8')); L = {r['n']: r for r in d['lines']}
lim = int(sys.argv[2]); c = 0
for r in d['lines']:
    if 'pair' in r and r['kind'] in ('dialogue', 'narration', 'choice'):
        print(S.sub('', r['raw']).strip(), '=>', S.sub('', L[r['pair']]['raw']).strip()); c += 1
        if c >= lim: break
