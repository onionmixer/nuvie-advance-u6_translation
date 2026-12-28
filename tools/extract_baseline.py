"""기존 번역에서 대응쌍을 뽑는다: 표제 이름, 머리말(키워드·조건), 빨강/파랑, 자리표시자."""
import sys, os, re, json, collections
P = sys.argv[1]
RED = re.compile(r'<span style="color:red">(.*?)</span>(\w*)'); BLUE = re.compile(r'<span style="color:blue">(.*?)</span>')
BOLD = re.compile(r"'''(.+?)'''")
titles = {}; hdr = collections.defaultdict(collections.Counter); kw = collections.defaultdict(collections.Counter); ph = collections.defaultdict(collections.Counter); choice = collections.defaultdict(collections.Counter)
PH = re.compile(r'<(?!span|/span|br|Br)[^<>]+>|\[[^\[\]]+\]|#')
for fn in sorted(os.listdir(P)):
    d = json.load(open(os.path.join(P, fn), encoding='utf-8')); L = {r['n']: r for r in d['lines']}
    for r in d['lines']:
        if r['kind'] == 'title':
            b = BOLD.findall(r['raw']); titles[d['page']] = b if b else [r['raw'].strip('= ')]
        if 'pair' in r:
            k = L[r['pair']]
            if r['kind'] in ('kw_header', 'cond_header'):
                hdr[BOLD.search(r['raw']).group(1)][BOLD.search(k['raw']).group(1)] += 1
            elif r['kind'] == 'choice' and k['kind'] == 'choice':
                a = re.match(r"^'{2,3}(.+?)'{2,3}", r['raw'].strip()); b = re.match(r"^'{2,3}(.+?)'{2,3}", k['raw'].strip())
                if a and b: choice[a.group(1)][b.group(1)] += 1
            if r['kind'] in ('dialogue', 'narration', 'choice'):
                reds = [(m.group(1) + m.group(2)) for m in RED.finditer(r['raw'])]; blues = BLUE.findall(k['raw'])
                if reds and len(reds) == len(blues):
                    for a, b in zip(reds, blues): kw[a.lower()][b] += 1
                pe = PH.findall(r['raw']); pk = PH.findall(k['raw'])
                if pe and len(pe) == len(pk):
                    for a, b in zip(pe, pk): ph[a][b] += 1
                elif pe: ph['MISMATCH'][d['page'] + ':' + str(r['n'])] += 1
out = {'titles': titles, 'headers': {a: dict(b) for a, b in hdr.items()}, 'choices': {a: dict(b) for a, b in choice.items()}, 'keywords_aligned': {a: dict(b) for a, b in kw.items()}, 'placeholders': {a: dict(b) for a, b in ph.items()}}
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('titles with korean', sum(1 for v in titles.values() if len(v) > 1), [v for v in titles.values() if len(v) > 1])
print('placeholders', {a: dict(b) for a, b in ph.items()})
print('choices', {a: dict(b) for a, b in choice.items()})
print('cond headers', {a: dict(b) for a, b in hdr.items() if not re.match('^[a-z,]+$', a)})
print('kw headers n', sum(1 for a in hdr if re.match('^[a-z,]+$', a)))
multi = {a: dict(b) for a, b in kw.items() if len(b) > 1}
print('keywords with several korean', len(multi), list(multi.items())[:40])
