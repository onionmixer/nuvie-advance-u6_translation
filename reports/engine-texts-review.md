# 엔진 글·물건 이름 번역 (계획 136에 넘기는 것) — 결과와 검토 판정

2026-12-28. 작성 방법은 `docs/lang/README.md`.

| 넘기는 파일 | 내용 | git |
|---|---|---|
| `u6_translation/engine/engine-texts.ko.tsv` | `docs/lang/engine-texts.tsv` 의 사본 + 다섯째 칸, 532/532줄 | 넣어도 됨 |
| `runtime/work/136/item-names.ko.tsv` | `item-names.tsv` 의 사본 + 다섯째 칸, 461/462개 | 원본 게임 자료라 넣지 않음 |

엔진 파일 만들기: `python3 -B tools/lang/engine_texts.py build ko u6_translation/engine/engine-texts.ko.tsv runtime/work/136/item-names.ko.tsv`
(번역 세션에서는 언어 폴더의 사본에서만 돌려 봄: 틀린 줄 0. `engine/nuvie/data/lang/ko/engine.txt` 는 만들지 않음.)

## 일부러 이렇게 한 것
- **1877번 `nothing` 은 비워 둠.** 이름을 주면 `Searching here, you find nothing.` 이 온 문장이 아니라 `{o}` 줄에 걸려(조각 경계 규칙) "빈 곳이 나왔다" 가 된다.
- 말투: 서술은 "-다", 상대를 부르는 따옴표 속 말은 "그대", 서술의 thou/thy 는 "당신"(대화 번역의 서술과 같음). 샤미노·셰리·베 렘의 말투는 대화 번역을 따름.
- `To` 뒤에는 방향, 사람, 그릇이 모두 오므로 "옮길 곳:". 그릇은 "(담기)"/"(꺼내기)" 가 앞에 붙는다.
- 플레이어가 친 글자 뒤에 붙는 `es`, `o` 와 각도의 N, S, E, W, "KAL LOR!", GSA(뜻을 확인하지 못함)는 원어.
- 뜻이 갈리는 이름은 원본 타일 그림으로 정함: hood(대장간 화덕 위 금속 덮개), fan(부채), trap(덫), passthrough(여닫는 나무판), 1217~1237번(가게 간판이라 사람이 아닌 가게 이름으로).

## 조립해 읽어 본 것
장면 기록의 영어 문장 1,000여 개를 이 번역으로 조립해 읽음(엔진과 같은 찾기 규칙의 파이썬판). 영어로 남은 것은 주문 이름·음절, 책과 표지판의 글로, 이 목록의 범위 밖이다.
- `Direction-east` 는 "방향-동" 으로 나온다. `converse.txt` 의 `V east` 가 `{d}` 보다 먼저 걸리기 때문이다(엔진 쪽에서 볼 일).

## codex 검토 판정 (40건: 반영 26, 기각 14)

| 지적 | 확인한 곳 | 판정 |
|---|---|---|
| `what?` 는 잘못된 글쇠에도 나옴 | `keybinding/Keys.cpp` handle_wrong_key_pressed | 채택: 뭐라고? |
| container = 그릇은 좁음 (글, 메뉴 2건) | `Event.cpp` 4101~4115 | 채택: 담는 물건, 보관함 |
| `No Reagents.` 는 하나만 모자라도 나옴 | `Magic.cpp` 575~599 | 채택: 시약이 모자란다. |
| new actor dolls 는 장비 창의 그림 | `VideoDialog.cpp` 216~225 | 채택 |
| command bar 는 아이콘 막대 | `InputDialog.cpp` 87 이하 | 채택: 명령 막대 |
| 도개교 넷: 열고 닫음 → 내리고 올림 | `U6UseCode.cpp` drawbridge_open/close | 채택 |
| 두루마리: 가고일어를 배움 | `U6UseCode.cpp` 5502~5504 | 부분: "공부한다!". 영어에 없는 "가고일어" 는 넣지 않음 |
| `To` + `out of` 는 출발점 | `Event.cpp` 4133 | 기각: "(꺼내기)" 가 앞에 붙어 구별됨 |
| dead tree, web, Zu Ylem·venom 의 세는 말, cleaver, plant, sack of grain, beehive, cutting table, meat, lit powder, foot rail, water wheel, charge, dead body | 타일 그림, `Homer` 417, `Boskin` 40, `Grison` 166, `Linda` 127, `Michelle` 54, `Dargoth` 167 | 채택(일부는 낱말을 달리함: 말라 죽은 나무, 거미집, 큰 식칼, 물레방아 바퀴, 충전된 주문) |
| curved heater → 뱀 문양 방패 | 타일에 뱀 문양이 있음 | 기각: 원문 이름이 뱀을 말하지 않음 |
| jug, small jug → 병 | 타일은 손잡이 둘 달린 항아리 | 기각 |
| oven spatula, hood, passthrough | 타일 | 기각: 지금 이름으로 뜻이 통함 |
| 조선소, 무기점, 화살 가게, 치료소 → 사람 이름 | 1217~1237번 타일은 모두 간판. `Nomaan` 은 armoury 를 무기점으로 옮김 | 기각 |
| crystal ball, lever, silver serpent 의 대화 쪽 표기 | `Penumbra` 93(수정구), `Lord_British` 46(지레)·493(은뱀) | 기각: 이 표는 그대로. 대화 쪽 표기 통일은 남은 일 |
