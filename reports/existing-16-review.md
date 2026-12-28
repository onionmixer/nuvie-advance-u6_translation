# 기존 번역 16쪽 검토 — 수정안

기존 쪽은 다시 번역하지 않는다. 아래는 codex 가 지적한 약 75건과 작업 중 발견한 것을, 해당 줄의 영어·한국어를 원문에서 뽑아(`tools/show_claims.py`) 하나씩 대조해 가른 결과다. 줄번호는 `source/wiki_raw/<Page>.wiki` 의 한국어 줄 기준. 위키 원문은 고치지 않았다.

> **2026-12-24 반영**: 사용자 결정에 따라 A 항목 전부를 `translated/<Page>.wiki` 에 반영했다(`glossary/existing_fixes.json` + `tools/apply_existing_fixes.py`, 35건 모두 정확히 한 곳씩 일치). Lord_British 294/302 는 게임 원본 `converse.a` 의 Lord British 스크립트를 풀어 확인했다(`tools/conv_dump.py`): `IF (NPC 9 가 일행에 있음) "Please take good care of my little friend." ENDIF "Ah, thou hast heard of my little friend?"` 이므로 한국어 조건이 맞고 위키의 영어 머리말 두 개가 서로 바뀌어 있었다. 영어 머리말 쪽을 고쳤다. B(표기 통일)와 C 는 반영하지 않았다.

## A. 고치기를 권하는 것 (끊김, 따옴표, 뜻이 달라진 곳)

| 쪽:줄 | 영어 | 현재 | 문제 | 수정안 |
|---|---|---|---|---|
| Lord_British:70, 74 | "They have been coming up through the dungeons." / "Thus far they have mainly been attacking the shrines of the eight virtues." | "저들은 던전을 통해 지상 세계로 나와서는 / 여덟 미덕의 성소를 집중적으로 공격하고 있지." | 두 영어 줄을 한 문장으로 이어 붙여 줄마다 따옴표가 깨져 있다 | "저들은 던전을 통해 지상으로 올라오고 있네." / "지금까지는 주로 여덟 미덕의 성소를 공격해 왔지." |
| Lord_British:106 | "If thou doth wish me to repeat all this later, thou need but ask." | 이 모든 이야기를 반복해 듣고 싶다면 말만 하게나." | 여는 따옴표 없음, later 빠짐 | "나중에 이 이야기를 다시 듣고 싶거든 말만 하게나." |
| Lord_British:243 | … carefully position it a few feet from thee. | … 조심스렇게 내려놓게. | 오타 | 조심스럽게 |
| Lord_British:287 | "Aye, Tholden is my chancellor." | 그래, 톨든이 짐의 비서관이네. | 따옴표 없음 | "그래, 톨든이 내 비서관이네." |
| Lord_British:296, 304 | Sherry not in party / Sherry in party | 셰리가 일행 중에 있다면 / 없다면 | 영어와 한국어 조건이 서로 반대다. 원본 스크립트 확인 결과 한국어가 맞음 | 영어 머리말 둘을 서로 바꿈 |
| Lord_British:316 | "I'm certain she is the only talking mouse …" | "아마 … 유일하게 말하는 생쥐일거야." | 확신이 추측으로 바뀜, 혼자만 해체 | "브리타니아를 통틀어 말하는 생쥐는 틀림없이 그 아이뿐일 걸세." |
| Lord_British:361 | "Bring the book back later, when thou art less burdened." | "… 책을 돌려주게나." | 다시 가져오라는 말이 돌려 달라는 말로 바뀜 | "짐을 좀 덜고 나서 그 책을 다시 가져오게나." |
| Lord_British:469 | "How wert the headlesses produced?" | "머리 없는 괴물은 누가 만들었나?" | 방법을 묻는 질문(복사 방지 문답이라 답이 달라짐) | "머리 없는 괴물은 어떻게 만들어졌는가?" |
| Lord_British:485 | "What creature art wisps oft mistaken for?" | "도깨비불로 흔히 오인하는 생물은 무엇인가?" | 오인의 방향이 반대 | "도깨비불은 흔히 어떤 생물로 오인되는가?" |
| Lord_British:497 | "What art reapers remnants of?" | "죽음의 신은 무엇의 일부분인가?" | reaper 는 괴물 이름, remnants 는 잔재 | "리퍼는 무엇의 잔재인가?" |
| Nystul:17 | "Hail to thee <Gender>, and well met." | 환영합니다, <성별>. 잘 오셨습니다." | 여는 따옴표 없음 | 따옴표 추가 |
| Nystul:73 | … perhaps she can decipher this book for thee. | … 분명 이 책을 판독할 수 있을 겁니다. | perhaps 가 확신으로 | "… 어쩌면 이 책을 해독해 줄 수 있을 겁니다." |
| Geoffrey:34 | "I sent a party of ten …" | "… 분대 하나를 파견했지." | 인원 열 명 빠짐 | "… 열 명으로 된 부대를 파견했지." |
| Geoffrey:82 | "I hope you've had a chance to visit Cove and speak with Gertan." | "… 기회가 생기기를 바라네." | 이미 다녀왔기를 바란다는 뜻 | "자네가 코브에 들러 저탄과 이야기해 보았기를 바라네." |
| Tholden:76 | "… they are no longer together, as they were when the Codex was recovered." | "경전을 되찾은 후 다른 룬들을 모두 한 곳에 모아 두었었지요. 하지만 지금은 아닙니다." | 되찾을 당시 함께 있었다는 말이 그 뒤에 모았다는 말로 바뀜 | "다른 룬들은 경전을 되찾을 때만 해도 한데 있었지만, 지금은 그렇지 않습니다." |
| Shamino:113 | "There is much to be learned from the animals …" | "… 저 동물들에 대해 많은 것을 배울 수 있어." | 동물에게서 배운다는 뜻 | "귀를 기울이기만 하면 동물들에게서 배울 게 많아." |
| Iolo:26 | "Iolo's the only name I remember having." (He pronounces his name 'Yo-low.') | "제 이름이 이올로가 아니었던 적은 한 번도 없었습니다만." | 괄호 속 발음 설명이 통째로 빠짐 | 뒤에 (그는 자기 이름을 '요-로'라고 발음한다.) 추가 |
| Anya:19 | "… I've just an hour to myself today." | "… 이제야 겨우 제 시간을 가지게 되었거든요." | 오늘 쉬는 시간이 한 시간뿐이라는 뜻 | "죄송합니다, <성별>. 오늘은 제 시간이 딱 한 시간뿐이라서요." |
| Anya:143 | "… she had scarce learned to walk when she first showed a gift for music." | "걸음마를 떼기도 전에 …" | 갓 뗐을 무렵 | "걸음마를 갓 뗐을 무렵부터 …" |
| Anya:369 | "… drinks to serve..." | "… 음식 나르랴..." | 음료 | "… 술 나르랴..." |
| Nan:78 | "Oh, yes. Perhaps if I wore those I could play..." | "아, 그렇지. 그걸 끼면 되겠네요..." | 키워드 play(빨강)에 대응하는 낱말이 없음 | "아, 그렇지. 그걸 끼면 <파랑>연주</파랑>할 수 있을지도 모르겠네요..." |
| Wisp:72 | "… as a form of address …" | "주소의 형태로 …" | address 는 호칭 | "'너'가 '나'에게 '<이름>'을 호칭으로 써 달라고 할 때 …" |
| Wisp:132 | — | ""실제 물리적 물질은 … | 여는 따옴표가 둘 | 하나로 |
| Wisp:136 | "Information has much greater worth." | "정보가 지니는 가치가 훨씬 더 크다 | 닫는 따옴표와 마침표 없음 | 추가 |
| Wisp:187 | "No further contact … was obtainable …" | "… 접촉하지 않았다." | 할 수 없었다는 뜻 | "그 뒤로 한동안 브리타니아와 더는 접촉할 수 없었다." |
| Wisp:278 | "… but it is 'your' decision to make." | "하지만 그 결정은 '네'가 한 것이다." | 결정은 상대의 몫이라는 뜻 | "하지만 그것은 '네'가 내릴 결정이다." |
| Compassion:15 | — | 머리속 | 맞춤법 | 머릿속 (다른 성소 쪽도 같음) |
| Dupre (영어 줄) | "They may be the toughest threat we've ever faced. | — | 영어 줄의 닫는 따옴표 없음(원문 흠) | 따옴표 추가 |
| Sherry (영어 줄 197) | ''yes'''-"Can I have some?" | — | 작은따옴표 하나가 모자라 굵은 글씨가 깨짐 | '''yes''' |
| Dupre:"연회" | — | <빨강>연회</빨강> | 한국어 줄에 빨강이 쓰임 | 파랑으로 |

## B. 표기·용어 통일 (새 번역은 오른쪽을 쓴다)

| 항목 | 기존 쪽의 상태 | 새 번역의 표기 |
|---|---|---|
| shrine | 성소(표제 4, Lord British 1) / 사원(표제 4, 본문 여러 곳) | 성소 |
| Minoc | 미녹(Iolo) / 마이녹(Guard) | 미녹 |
| Conservatory | 음악원(Tholden) / 음악 학교(Anya) | 음악원 |
| Artisan's Guild | 예술인 조합(Iolo) | 장인 조합 |
| Lord British 의 1인칭 | 나 / 짐(2곳) | 나 |
| Party full | 동료가 다 찼다면(Sherry) | 일행이 다 찼다면 |
| 미덕 이름 | 동정심(Compassion 성소 본문) | 동정 |
| 키워드 span | "Lord Brit" 을 한 span 으로(7곳), "British" 통째로(2곳) | 낱말마다 따로, 머리말 글자 수만큼 |
| 성소 쪽 선택지 | '''yes'''- / '''no'''- 를 영어 그대로 둔 곳 | '''예'''- / '''아니오'''- |

## C. 고치지 않아도 되는 것으로 본 지적 (기록만)

의도한 의역이거나 어감 차이로 판단했다.
- Chuckles 24, 33, 46, 91, 126, 155, 235: 각운·말장난을 한국어 말놀이로 바꾼 것(Tom, Dick and Harry → 어중이떠중이 등).
- "I cannot help thee with that." 을 "무슨 말씀이신지 모르겠어요" 로 옮긴 것(Nan 145, Anya 391): 모르는 낱말을 들었을 때의 응답이라는 쓰임에 맞춘 의역. 새 번역은 "그건 도와 드릴 수 없습니다" 계열로 옮긴다.
- Introduction 의 묘사 재구성(Dupre 11, Matt 9, Anya 9), Nan 26(Lady 생략), Nan 118, Ariana 21(parents → 엄마), Kenneth 132·172, Shamino 47·100·122, Iolo 177·190(join her)·284, Lord_British 192·353·365(copy → 필사본), Nystul 41·65, Tholden 80·119, Sherry 81·174·211·240, Anya 57·66·186·198·329·341·349·382, Wisp 51·200·217·250·266.
