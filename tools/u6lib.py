"""공용: 키워드 빨강 표시, 초안 읽기, 페이지 조립."""
import re, json, os
HAN = re.compile('[가-힣]')
RED_O = '<span style="color:red">'; BLUE_O = '<span style="color:blue">'; SPAN_C = '</span>'
NO_MARK = {'name', 'job', 'bye', 'other', 'yes', 'no'}
PH = re.compile(r'<(?!span |/span>|br>|Br>)[^<>]+>|\[[^\[\]]+\]')
CONTENT = ('dialogue', 'narration', 'choice')

def page_keywords(lines):
    kws = []
    for r in lines:
        if r['kind'] == 'kw_header':
            for k in r['keywords']:
                k = k.strip()
                if k and k not in NO_MARK and k not in kws: kws.append(k)
    return sorted(kws, key=len, reverse=True)

def mark_red(raw, kws, skip=()):
    """머리말 키워드로 시작하는 낱말의 앞부분을 빨강으로 감싼다. 자리표시자와 '''굵은''' 선택지 머리 안은 건드리지 않는다."""
    if RED_O in raw or not kws: return raw
    protected = [(m.start(), m.end()) for m in PH.finditer(raw)]
    m = re.match(r"^\s*'{2,3}.+?'{2,3}\s*-", raw)
    if m: protected.append((0, m.end()))
    out = []; pos = 0
    for w in re.finditer(r"[A-Za-z][A-Za-z']*", raw):
        if any(a <= w.start() < b for a, b in protected): continue
        word = w.group(0); low = word.lower()
        for k in kws:
            if low.startswith(k) and k not in skip and (len(k) > 2 or low == k):
                out.append(raw[pos:w.start()]); out.append(RED_O + word[:len(k)] + SPAN_C); pos = w.start() + len(k); break
    out.append(raw[pos:])
    return ''.join(out)

def strip_red(s): return re.sub(re.escape(RED_O) + '(.*?)' + re.escape(SPAN_C), r'\1', s)

def blue(s):
    """초안의 {낱말} 을 파랑 span 으로."""
    return re.sub(r'\{([^{}]+)\}', lambda m: BLUE_O + m.group(1) + SPAN_C, s)

def read_draft(path):
    """줄 형식: 'N|한국어' (번역), '-N|kw1,kw2' (N행에서 그 키워드의 빨강 표시를 뺀다), '#' 주석, 'T|한글 표제'."""
    tr = {}; skip = {}; title = None
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        key, _, val = ln.partition('|')
        if key == 'T': title = val
        elif key.startswith('-'): skip[int(key[1:])] = set(x.strip() for x in val.split(','))
        else: tr[int(key)] = val
    return tr, skip, title

def load(parsed_dir, page): return json.load(open(os.path.join(parsed_dir, page + '.json'), encoding='utf-8'))['lines']

def needs_ko(r):
    return r.get('lang') == 'en' and 'pair' not in r and r['kind'] in CONTENT + ('kw_header', 'cond_header')
