import sys, os, re, json, urllib.parse
HAN = re.compile('[가-힣]')
d = sys.argv[1]
rows = []
for fn in sorted(os.listdir(d)):
    t = open(os.path.join(d, fn), encoding='utf-8', errors='replace').read()
    lines = [l.strip() for l in t.split('\n') if l.strip()]
    body = [l for l in lines if not l.startswith('[[') and not l.startswith('=')]
    han = [l for l in body if HAN.search(l)]
    eng = [l for l in body if not HAN.search(l) and re.search('[A-Za-z]{3}', l)]
    engq = [l for l in eng if '"' in l]
    hanq = [l for l in han if '"' in l]
    img = re.findall(r'\[\[(?:image|Image|파일|File):([^\]|]+)', t)
    intro = 'Introduction' in t
    words = sum(len(re.sub('<[^>]+>', '', l).split()) for l in eng)
    rows.append(dict(page=urllib.parse.unquote(fn[:-5]), bytes=len(t.encode()), eng=len(eng), engq=len(engq), han=len(han), hanq=len(hanq), words=words, img=img[:1], intro=intro))
json.dump(rows, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
tot = lambda k: sum(r[k] for r in rows)
print('pages', len(rows), 'bytes', tot('bytes'), 'eng lines', tot('eng'), 'engq', tot('engq'), 'han lines', tot('han'), 'hanq', tot('hanq'), 'eng words', tot('words'))
print('no image:', [r['page'] for r in rows if not r['img']])
print('no intro:', [r['page'] for r in rows if not r['intro']])
def ratio(r): return r['hanq'] / r['engq'] if r['engq'] else -1
full = [r for r in rows if ratio(r) >= 0.9]
part = [r for r in rows if 0.1 <= ratio(r) < 0.9]
none = [r for r in rows if 0 <= ratio(r) < 0.1]
odd = [r for r in rows if ratio(r) < 0]
print('full>=0.9:', len(full), 'partial:', len(part), 'none<0.1:', len(none), 'odd:', [r['page'] for r in odd])
print('FULL:', [r['page'] for r in full])
print('PARTIAL:', [(r['page'], r['engq'], r['hanq']) for r in part])
print('words in none:', sum(r['words'] for r in none), 'in partial:', sum(r['words'] for r in part), 'in full:', sum(r['words'] for r in full))
print('biggest:', sorted([(r['bytes'], r['page']) for r in rows])[-12:])
print('smallest:', sorted([(r['bytes'], r['page']) for r in rows])[:8])
