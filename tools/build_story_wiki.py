#!/usr/bin/env python3
"""The translated books, spells and scenes (plan 137) as three wiki pages in the format of the other pages (English / blank / Korean).
usage: python3 -I tools/build_story_wiki.py   (from u6_translation/)  -> work/wiki_new/Ultima6_{Books,Spells,Story}.wiki
The books are original data: work/ is not in git. Runes stay as they are (nowiki); the marks of the window (& * \h \e) are left out."""
import re
from pathlib import Path
T = Path(__file__).resolve().parents[1]; R = T.parent
OUT = T / 'work/wiki_new'; OUT.mkdir(parents=True, exist_ok=True)
def rows(p): return [(l.split('\t') + [''] * 5)[:5] for l in p.read_text(encoding='utf-8').split('\n') if l.strip() and l[0] != '#']
def safe(s):
    s = s.strip()
    s = re.sub(r'<[^>]*>', lambda m: '<nowiki>%s</nowiki>' % m[0], s) if RUNES else s
    return '<nowiki>%s</nowiki>%s' % (s[0], s[1:]) if s and s[0] in '*#:;=' else s
def pair(e, k): return [safe(e), '', safe(k), '', '']
def page(name, en, ko, intro, body):
    out = ["=='''%s'''<br><br>'''%s'''==" % (en, ko), '', '', '', '===Introduction===', '']
    for l in intro: out += [l, '']
    (OUT / name).write_text('\n'.join(out + body + ['', '[[Category:Ultima6Translation]]']), encoding='utf-8')
def head(s, n=3): return ['', '=' * n + s + '=' * n, '']
# ---- books ----
RUNES = True
def paras(t):
    t = re.sub(r'\\[he]', '', t).replace('&', '')
    return [[l.strip() for l in p.split('\\n') if l.strip()] for p in re.split(r'(?:\\n\s*){2,}|\*(?:\\n)?', t) if p.replace('\\n', '').strip()]
def text(e, k):
    a, b = paras(e), paras(k)
    assert len(a) == len(b), (e[:60], len(a), len(b))
    out = []
    for x, y in zip(a, b):
        if len(x) == len(y):
            for p in zip(x, y): out.append(p)
        else: out.append(('<br>'.join(x), '<br>'.join(y)))
    return out
def fmt(s): return '<br>'.join(safe(x) for x in s.split('<br>'))
SECT = ['책', '가고일의 책', '두루마리와 문서', '그림', '표지판', '가고일의 표지판']
secs = {s: [] for s in SECT}; nb = 0
for key, e, what, _, k in rows(R / 'runtime/work/137/books.ko.tsv'):
    n = int(key[2:]); rune = '<' in e
    s = '가고일의 책' if rune and 'book' in what else '가고일의 표지판' if rune else '책' if what == 'book' else '그림' if what == 'picture' else '표지판' if what == 'sign' else '두루마리와 문서'
    t = text(e, k)
    if s in ('책', '가고일의 책') or n in (123, 128):
        title = {58: '엠파이어 호의 항해 일지', 123: '열기구 설계도', 128: '궁극의 지혜의 경전'}.get(n) or next(y for x, y in t if not y.startswith('<')).split('<br>')[0]
        secs[s] += head(title, 4)
    for x, y in t:
        if x == y and x.startswith('<'): secs[s] += [fmt(x), '', '']          # (runes alone: once)
        else: secs[s] += [fmt(x), '', fmt(y), '', '']
    nb += 1
page('Ultima6_Books.wiki', 'Books', '책과 표지판', [
 'the books, scrolls, signs and pictures of the world, as the game shows them when they are read.',
 '게임 속 책, 두루마리, 표지판, 그림을 읽을 때 나오는 글이다.',
 'Text in < > is written in runes and is left as it is. What follows it is its meaning, seen only after learning Gargish.',
 '< > 안은 룬으로 적힌 글이라 그대로 두었다. 뒤따르는 글은 그 풀이로, 가고일어를 배운 뒤에만 보인다.'], sum((head(s) + secs[s] for s in SECT), []))
print('books', nb)
# ---- spells ----
RUNES = False
ko = {(c[0], c[1]): c[4] for c in rows(T / 'engine/spell-texts.ko.tsv')}
circ = {}
for m in re.finditer(r'^magic_init\("([^"]*)", *"[^"]*", *\w+, *(\d+), *(\d+)', (R / 'engine/nuvie/data/scripts/u6/magic.lua').read_text(encoding='utf-8', errors='replace'), re.M):
    circ.setdefault(int(m[2]), []).append(m[1])
body = []; ns = 0
for c in sorted(circ):
    body += head('제%d서클' % c)
    for x in circ[c]: body += pair(x, ko.pop(('C', x))); ns += 1
body += head('주문서의 표시')
for key, k in list(ko.items()):
    if key[0] == 'W': body += pair(key[1], k); ko.pop(key)
page('Ultima6_Spells.wiki', 'Spells', '주문', [
 'the names of the spells, by circle. The words of power (such as "In Lor") are typed by the player and are not translated.',
 '서클별 주문 이름이다. 주문의 음절("In Lor" 등)은 플레이어가 치는 글이라 번역하지 않았다.'], body)
print('spells', ns, 'left out', sorted(ko))
# ---- scenes ----
def scene(t, k):
    t = t.replace('\\q', '"').replace('\\n', '<br>').replace('\\\\', '\\').replace('{n}', '#')
    if '{s}' in t: t = t.replace('{s}', '<Time>' if 'Prophet' in t or '만에' in t else ('<이름>' if k else '<Avatar Name>'))
    return t.replace('<Time>', '<시간>' if k else '<nowiki><Time></nowiki>')          # (<Time> alone is a tag of HTML)
def where(kind, w):
    if kind[0] == 'G': return '그림 속 글자'
    f, _, fn = w.partition(' ')
    return '끝 장면' if f == 'ending' else {'intro': '제단 장면', 'gypsy_ask_questions': '집시의 질문', 'create_character': '인물 만들기', 'game_in_progress': '인물 만들기', 'lounge_sequence': '시작 장면',
        'window_text': '시작 장면', 'stones_sequence': '시작 장면'}.get(fn.split(',')[0]) or ('제작진' if fn.startswith('ack') else '캐릭터 옮겨 오기')
order = ['시작 장면', '인물 만들기', '집시의 질문', '캐릭터 옮겨 오기', '제작진', '제단 장면', '끝 장면', '그림 속 글자']
secs = {s: [] for s in order}; nc = 0
for kind, e, w, _, k in rows(T / 'engine/scene-texts.ko.tsv'):
    secs[where(kind, w)] += pair(scene(e, 0), scene(k, 1)); nc += 1
page('Ultima6_Story.wiki', 'Story', '시작과 끝 장면', [
 'the texts of the opening, the making of a character, the ending, and the letters in the pictures of the menus.',
 '시작 장면, 인물 만들기, 끝 장면의 글과 메뉴 그림 속 글자다.'], sum((head(s) + secs[s] for s in order), []))
print('scenes', nc)
