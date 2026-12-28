# 책, 주문, 시작과 끝 장면 번역 (계획 137에 넘기는 것) — 결과와 검토 판정

2026-12-28. 작성 방법은 `docs/lang/README.md` 의 "책, 주문, 시작과 끝 장면".

| 넘기는 파일 | 내용 | git |
|---|---|---|
| `runtime/work/137/books.ko.tsv` | 책과 표지판 102/102 | 원본 자료라 넣지 않음 |
| `u6_translation/engine/spell-texts.ko.tsv` | 주문 93/93 | 넣어도 됨 |
| `u6_translation/engine/scene-texts.ko.tsv` | 시작과 끝 장면, 그림 속 글자 140/140(메인 메뉴 5줄은 2026-12-29에 뺌: 원본 영문 그대로) | 넣어도 됨 |

엔진 파일 만들기: `python3 -B tools/lang/story_texts.py build ko runtime/work/137/books.ko.tsv u6_translation/engine/spell-texts.ko.tsv u6_translation/engine/scene-texts.ko.tsv`
(언어 폴더의 사본에서만 돌려 봄: 틀린 줄 0. 게임 화면으로는 보지 않음.)

## 이렇게 한 것
- 말투: 집시는 하오체, 로드 브리티시와 듀프레는 하게체, 서술은 "-다", 척클스의 쪽지(48~54번)는 해체. 가고일의 책은 영어가 보통 문장이라 명사형이 아니라 "-다".
- 집시의 질문은 A, B 마다 영어의 미덕 이름(정직, 동정, 용맹, 정의, 희생, 명예, 영성, 겸양)이 그대로 들어가게 함.
- 책 제목, 사람, 땅 이름은 대화 번역(특히 `Thariand` 의 책 목록)과 같게. 57번 시는 `Lord_British` 의 번역을 그대로 씀.
- 만트라(77, 127번)는 치는 글이라 로마자 그대로.
- 끝의 축하 글은 줄마다 어순을 바꿈: "그대는 울티마 VI: 거짓 예언자를 / 2년 3개월 1일 만에 완수하였소. / 그대의 위업을 오리진 시스템즈의 / 로드 브리티시에게 알리시오!"
- 주문 이름은 효과를 보고 정함: Conjure 생물 소환, Summon 악마 소환, Clone 생물 복제, Replicate 물건 복제, Slime 슬라임 만들기.

## codex 검토 판정 (48건: 반영 36, 기각 12)

| 지적 | 확인한 곳 | 판정 |
|---|---|---|
| 집시의 질문 11건: 세지 않은 금화, 맹세를 지킴(4), 신성하게 여김, 자신의 공, 휴대식량, 유언, 평민, 수련생 | 영어 원문, `terms.tsv` | 채택 |
| `arms of thy ancestors` 는 가문의 문장일 수 있음 | 영어 원문 | 부분: 두 뜻을 다 담아 "가문을 잇겠소" |
| `proven ready` 는 현재, `velvet covered` 는 책의 꾸밈, `For Virtue's sake`, 메뉴 이름의 통일 | 영어 원문, 목록 | 채택 |
| Authorities 를 사법 당국으로 | 영어 원문 | 기각: "관리들" 로 통함 |
| "맞으리다" 가 하오체가 아님 | | 기각: `-리다` 는 하오체 |
| "끊어 낸다" 를 붙여 씀 | | 기각: 한 낱말이 아님 |
| `eloquence` | 영어 원문 | 기각: 지금 문장에 "유창하게" 가 있음 |
| New Sex 를 "성별 변경(S)", ESC-Abort 를 "취소(ESC/A)" | 목록의 칸 수 6, 8 | 기각: 8칸, 9칸이라 넘침 |
| Help, Lock, Mass Awaken, Dispel Field, Mass Dispel, Great Heal, Conjure, Summon, Clone, Slime | `magic/` 의 lua | 채택(Help 는 "구원", Slime 은 "슬라임 만들기") |
| Peer, Disable, Reveal, Monster Invisible | `magic/` 의 lua | 기각: 지금 이름이 효과와 맞음. 마지막 것은 목록에 나오지 않음 |
| 책 52, 56, 61, 67, 69, 70, 71, 106, 123(2건) | 영어 원문, `Linda`, `Marissa` | 채택 |
| 57번 시의 "쇠락의 때가 왔다네" | `Lord_British` | 기각: 같은 시의 이미 있는 번역과 맞춤 |
| 76번 "흰토끼" 를 띄어 씀 | | 기각: 한 낱말 |
