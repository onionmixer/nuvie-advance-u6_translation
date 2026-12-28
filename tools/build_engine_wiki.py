#!/usr/bin/env python3
"""The translated engine texts and item names (plan 136) as two wiki pages in the format of the dialogue pages (English / blank / Korean).
usage: python3 -I tools/build_engine_wiki.py   (from u6_translation/)  -> work/wiki_new/Ultima6_Engine_Texts.wiki, Ultima6_Item_Names.wiki
The slots become the wiki's placeholders ({o} <Item Name>, {a} <Character Name>, {n} #, {d} <Direction>/<방향>, {s} <Name>) and a particle
choice \\1{이|가} its second form, as glossary/style-guide.md section 5 has it. The item names are original data: work/ is not in git."""
import re, sys
from pathlib import Path
T = Path(__file__).resolve().parents[1]; R = T.parent
SECT = {
 'Commands': '명령', 'What a command was given': '명령의 대상', 'Look': '살펴보기', 'Attack and what comes of it': '공격과 그 결과',
 'Party, rest, food': '일행, 휴식, 음식', 'Use': '사용', 'Magic': '마법', "The guard's arrest": '경비병의 체포', 'The names of places': '방향, 장소, 옆 창의 낱말',
 'Effect.cpp': '그 밖의 메시지', 'The menus of nuvie: labels': 'nuvie 메뉴: 항목', 'The menus of nuvie: buttons': 'nuvie 메뉴: 단추',
 'The question before leaving': 'nuvie 메뉴: 종료 확인과 저장 창', 'Notices over the map': 'nuvie: 지도 위 알림', 'The command bar of the new style': 'nuvie: 새 명령 막대'}
def show(t, ko):
    t = re.sub(r'\\[0-9]\{[^|}]*\|([^}]*)\}', r'\1', t)
    for a, b in (('{o}', '<Item Name>'), ('{a}', '<Character Name>'), ('{n}', '#'), ('{d}', '<방향>' if ko else '<Direction>'), ('{s}', '<Name>')):
        t = t.replace(a, b)
    t = re.sub(r'^(es|o)(?=\\n)', lambda m: '(Y)es' if m[1] == 'es' else '(N)o', t)
    return t.replace('\\n', '<br>')
def page(en, ko, intro, body):
    out = ["=='''%s'''<br><br>'''%s'''==" % (en, ko), '', '', '', '===Introduction===', '']
    for l in intro: out += [l, '']
    return '\n'.join(out + body + ['', '[[Category:Ultima6Translation]]'])
def pair(e, k): return [e, '', k, '', '']
out = T / 'work/wiki_new'; out.mkdir(parents=True, exist_ok=True)
secs = {}; seen = set(); n = skipped = 0
MAGIC = {'Magic.cpp', 'detect_magic.lua', 'detect_trap.lua', 'telekinesis.lua', 'unlock_magic.lua', 'magic_lock.lua', 'peer.lua', 'fire_field.lua',
         'enchant.lua', 'wing_strike.lua', 'resurrect.lua', 'summon.lua', 'magic.lua'}
USE = {'U6UseCode.cpp', 'UseCode.cpp', 'U6Lockable.h'}
for l in (T / 'engine/engine-texts.ko.tsv').read_text(encoding='utf-8').split('\n'):
    if l.startswith('#'):
        h = l[2:].strip()
        if re.fullmatch(r'\w+\.(cpp|lua|h)', h):       # the lines listed under a source file
            block = secs.setdefault('마법' if h in MAGIC else '사용' if h in USE else '그 밖의 메시지', {}); seen.add('Effect.cpp')
        else:
            for k, v in SECT.items():
                if h.startswith(k): block = secs.setdefault(v, {}); seen.add(k); break
        continue
    if not l: continue
    kind, e, _, note, k = l.split('\t')
    if kind == 'X' or not re.search('[A-Za-z]', re.sub(r'\{[oands]\}', '', e)): skipped += 1; continue   # (how things are counted; a slot alone)
    p = (show(e, 0), show(k, 1))
    if p in block: skipped += 1; continue                     # (point / points: the same Korean)
    block[p] = 1; n += 1
assert seen == set(SECT), set(SECT) - seen
body = []
for v in SECT.values():
    body += ['', '===%s===' % v, '']
    for p in secs[v]: body += pair(*p)
(out / 'Ultima6_Engine_Texts.wiki').write_text(page('Engine Texts', '엔진 메시지', [
 "the texts the game itself shows outside of the conversations: commands, results, warnings, and the menus of nuvie.",
 '대화가 아닌, 게임이 직접 보여 주는 글이다. 명령, 결과, 경고, 그리고 nuvie 자체의 메뉴가 들어 있다.'], body), encoding='utf-8')
print('texts', n, 'skipped', skipped)
body = []; m = 0; last = None
for l in (R / 'runtime/work/136/item-names.ko.tsv').read_text(encoding='utf-8').split('\n'):
    if not l or l[0] == '#': continue
    tiles, one, many, _, k = l.split('\t')
    if not k: continue
    t = int(tiles.split(',')[0])
    s = '지형' if t < 363 else '무기, 방어구, 마법 물건' if t < 613 else '생활용품, 가구, 건물' if t < 1261 else '생물, 인물, 그 밖의 것'
    if s != last: body += ['', '===%s===' % s, '']; last = s
    k, _, u = k.partition('|')
    body += pair(one + (' / ' + many if many else ''), k + (' (#%s)' % u if u else '')); m += 1
(out / 'Ultima6_Item_Names.wiki').write_text(page('Item Names', '물건, 지형, 생물 이름', [
 'the names of things, terrain and creatures, as Look shows them. (#...) is the unit they are counted by.',
 '살펴보기 등에서 나오는 물건, 지형, 생물의 이름이다. (#자루) 같은 표시는 수를 셀 때의 단위이며, 없으면 "개" 로 센다.'], body), encoding='utf-8')
print('names', m)
