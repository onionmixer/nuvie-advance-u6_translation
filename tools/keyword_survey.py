import sys, os, re, collections
d = sys.argv[1]
full = ['Anya','Ariana','Chuckles','Dupre','Guard','Iolo','Kenneth','Lord_British','Nan','Shamino','Sherry','Tholden']
HAN = re.compile('[가-힣]')
RED = re.compile(r'<span style="color:red">(.*?)</span>')
BLUE = re.compile(r'<span style="color:blue">(.*?)</span>')
lens = collections.Counter(); shape = collections.Counter(); bl = collections.Counter(); spanfmt = collections.Counter()
hdr_fmt = collections.Counter(); ex = collections.defaultdict(list)
tot_marked = tot_unmarked = 0; nokw = collections.Counter(); redwrong = []
for p in full:
    t = open(os.path.join(d, p + '.wiki'), encoding='utf-8').read()
    for m in re.finditer(r'<span[^>]*>', t): spanfmt[m.group(0)] += 1
    lines = t.split('\n')
    kws = set(); specials = {'name','job','bye','other','join','leav'}
    for i, l in enumerate(lines):
        m = re.match(r"^'''([a-z][a-z, ]*)'''( ?): ?$", l)
        if m:
            hdr_fmt[repr(l[len(m.group(1)) + 6:])] += 1
            for k in m.group(1).split(','): kws.add(k.strip())
            # next nonblank line
            j = i + 1
            while j < len(lines) and not lines[j].strip(): j += 1
            nxt = lines[j] if j < len(lines) else ''
            hdr_fmt['next_is_korean_header' if re.match(r"^'''[^']*[가-힣][^']*''' ?: ?$", nxt) else 'next_other'] += 1
            hdr_fmt['blank_between=%d' % (j - i - 1)] += 1
    eng = [l for l in lines if not HAN.search(l) and not l.startswith("'''") and not l.startswith('=')]
    for l in eng:
        for m in RED.finditer(l):
            c = m.group(1); lens[len(c)] += 1
            after = l[m.end():m.end() + 1]; before = l[m.start() - 1:m.start()] if m.start() else ''
            shape[('prefix' if after.isalpha() else 'whole') + ('/midword' if before.isalpha() else '')] += 1
            if c.lower() not in kws: nokw[p] += 1; ex['red_not_in_headers'].append((p, c))
            if ' ' in c: ex['red_with_space'].append((p, c))
        plain = RED.sub(lambda m: '\x01' + m.group(1) + '\x02', l)
        for k in kws:
            for m in re.finditer(r'(?<![A-Za-z\x02])(\x01?)' + re.escape(k), plain, re.I):
                if m.group(1): tot_marked += 1
                else:
                    tot_unmarked += 1
                    if len(ex['unmarked']) < 14: ex['unmarked'].append((p, k, plain[max(0, m.start() - 25):m.start() + 20].replace('\x01', '[').replace('\x02', ']')))
    for l in lines:
        if HAN.search(l):
            for m in BLUE.finditer(l): bl[len(m.group(1))] += 1
            if RED.search(l): ex['red_in_korean'].append((p, l[:80]))
print('span formats', dict(spanfmt))
print('red len', sorted(lens.items())); print('red shape', dict(shape)); print('blue len', sorted(bl.items()))
print('header fmt', dict(hdr_fmt))
print('kw occurrences marked', tot_marked, 'unmarked', tot_unmarked)
print('red not in any header', dict(nokw), ex['red_not_in_headers'][:15])
print('red with space', ex['red_with_space'][:8])
print('unmarked ex', ex['unmarked'])
print('red in korean', ex['red_in_korean'][:5])
