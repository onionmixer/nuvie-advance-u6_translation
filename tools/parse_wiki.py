"""위키 원문을 줄 단위로 분류해 parsed/<Page>.json 으로 저장하고 왕복 시험을 한다.
kind: blank image title section category kw_header ko_header cond_header choice dialogue narration
lang: en / ko (내용 줄에만). pair: 영어 내용 줄 다음의 첫 비어 있지 않은 줄이 한국어 줄이면 그 줄 번호.
speaker: 줄 안에 명시된 화자만(says X 꼴). 없으면 None(= 화자 미확정, 4단계에서 사람이 판정)."""
import sys, os, re, json, collections
HAN = re.compile('[가-힣]')
BOLD_HDR = re.compile(r"^'''(.+?)'''\s*:\s*$")
CHOICE = re.compile(r"^'{2,3}(.+?)'{2,3}\s*-")
SAYS = re.compile(r'"\s*,?\s*(?:says|said|asks|replies|adds|whispers|shouts|exclaims|interrupts|mutters|continues)\s+([A-Z][A-Za-z\']+(?: [A-Z][A-Za-z]+)?)|^([A-Z][A-Za-z\']+(?: [A-Z][a-z]+)?)\s+(?:says|asks|replies|adds|whispers|shouts|exclaims|interrupts|mutters|turns)\b')
STRIP = re.compile(r'<span style="color:(?:red|blue)">|</span>|<br>|<Br>')
def classify(l):
    s = l.strip()
    if not s: return 'blank'
    if re.match(r'^\[\[(image|Image|파일|File):', s): return 'image'
    if re.match(r'^\[\[Category:', s): return 'category'
    if re.match(r'^===.*===$', s): return 'section'
    if re.match(r'^==.*==$', s): return 'title'
    m = BOLD_HDR.match(s)
    if m:
        c = m.group(1)
        if HAN.search(c): return 'ko_header'
        if re.match(r'^[a-z][a-z\' ]*(,\s*[a-z][a-z\' ]*)*$', c) and c not in ('yes', 'no'): return 'kw_header'
        return 'cond_header'
    if CHOICE.match(s): return 'choice'
    if '"' in s: return 'dialogue'
    return 'narration'
def parse(text):
    lines = text.split('\n')
    rows = []
    for i, l in enumerate(lines):
        k = classify(l)
        r = {'n': i + 1, 'kind': k, 'raw': l}
        if k in ('choice', 'dialogue', 'narration', 'kw_header', 'cond_header', 'ko_header'):
            r['lang'] = 'ko' if HAN.search(l) else 'en'
        if k == 'kw_header':
            r['keywords'] = [x.strip() for x in BOLD_HDR.match(l.strip()).group(1).split(',')]
        if k in ('dialogue', 'choice') and r.get('lang') == 'en':
            m = SAYS.search(STRIP.sub('', l))
            r['speaker'] = (m.group(1) or m.group(2)) if m else None
        rows.append(r)
    content = [r for r in rows if r['kind'] != 'blank']
    for a, b in zip(content, content[1:]):
        if a.get('lang') == 'en' and b.get('lang') == 'ko' and (a['kind'] == b['kind'] or (a['kind'] in ('kw_header', 'cond_header') and b['kind'] == 'ko_header') or {a['kind'], b['kind']} <= {'dialogue', 'narration', 'choice'}):
            a['pair'] = b['n']; b['pair_of'] = a['n']
    return rows
if __name__ == '__main__':
    raw, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    kinds = collections.Counter(); bad = []; orphan_ko = []; conds = collections.Counter(); todo = collections.Counter(); spk = collections.Counter()
    for fn in sorted(os.listdir(raw)):
        text = open(os.path.join(raw, fn), encoding='utf-8', newline='').read()
        rows = parse(text)
        if '\n'.join(r['raw'] for r in rows) != text: bad.append(fn)
        json.dump({'page': fn[:-5], 'lines': rows}, open(os.path.join(out, fn[:-5] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        for r in rows:
            kinds[(r['kind'], r.get('lang', '-'))] += 1
            if r.get('lang') == 'ko' and 'pair_of' not in r: orphan_ko.append((fn[:-5], r['n'], r['raw'][:50]))
            if r['kind'] == 'cond_header' and r['lang'] == 'en': conds[BOLD_HDR.match(r['raw'].strip()).group(1)] += 1
            if r.get('lang') == 'en' and 'pair' not in r and r['kind'] in ('dialogue', 'narration', 'choice', 'kw_header', 'cond_header'): todo[r['kind']] += 1
            if r.get('speaker'): spk[r['speaker']] += 1
    print('round-trip failures', bad)
    print('kinds', sorted(kinds.items()))
    print('english lines without korean pair', dict(todo), sum(todo.values()))
    print('korean lines without english', len(orphan_ko), orphan_ko[:25])
    print('distinct cond headers', len(conds), conds.most_common(40))
    print('explicit speakers', spk.most_common(40))
    json.dump(sorted(conds.items(), key=lambda x: -x[1]), open(os.path.join(out, '..', 'work', 'cond_headers.json'), 'w'), ensure_ascii=False, indent=0)
