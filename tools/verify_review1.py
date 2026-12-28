import sys, os, re
d = sys.argv[1]
pages = {fn[:-5]: open(os.path.join(d, fn), encoding='utf-8').read() for fn in os.listdir(d)}
full = ['Anya','Ariana','Chuckles','Dupre','Geoffrey','Guard','Iolo','Kenneth','Lord_British','Matt','Nan','Nystul','Shamino','Sherry','Tholden','Wisp']
for c in ('red', 'blue'):
    print(c, [p for p in full if not re.search('color:' + c, pages[p])], sum(1 for p in pages if p not in full and re.search('color:' + c, pages[p])))
for tag in ('<성별>', '[Time of Day]', '<Time of Day>'):
    print(tag, sum(t.count(tag) for t in pages.values()), [p for p, t in pages.items() if tag in t][:8])
at = [(p, len(re.findall(r'@\w', t))) for p, t in pages.items() if re.search(r'@\w', t)]
print('@word pages', len(at), 'total', sum(n for _, n in at), sorted(at, key=lambda x: -x[1])[:6])
print('[..] bracket tokens', sorted(set(re.findall(r'\[[A-Z][A-Za-z ]+\]', ' '.join(pages.values())))))
hash_lines = [(p, l) for p, t in pages.items() for l in t.split('\n') if re.search(r'#', l)]
print('# lines', len(hash_lines), 'pages', len(set(p for p, _ in hash_lines)), hash_lines[:3])
star = sum(t.count('"*') for t in pages.values()); print('quote-star', star)
