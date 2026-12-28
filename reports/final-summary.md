# 번역 작업 결과 요약 (2026-12-24)

## 범위

- 위키 200쪽 가운데 기존 완역 16쪽과 Ed 는 손대지 않음(수정 제안은 `existing-16-review.md`).
- 새로 번역한 183쪽: `drafts/<Page>.txt`(초안) → `tools/build_page.py` → `translated/<Page>.wiki`(영어 원문 + 한국어 대역, 키워드 빨강/파랑 포함).
- 번역 줄 수 9,130(초안 기준). 조립본에서 영어 줄 10,346개가 한국어 줄과 짝을 이룸. 전 쪽 build errors 0.
- 남은 build 경고 78건은 모두 원어로 둔 줄: 부활 주문 음절(Doman/thixus/anretu), 만트라, 가고일어 외침, 도서 청구기호, 말장난 원어 병기, 원문의 깨진 자리표시자.

## 번역·검토 방식

- 번역: Claude(직접 15쪽 + 보조 에이전트 묶음 1~18). 인물 자료(`source/web/research_*.md`, 초상 메모), 문체 지침, 용어집을 보고 인물마다 어투를 정함. 정한 어투는 각 초안 첫머리 주석에 있음.
- 검토: codex 는 검토만. 묶음마다 맡겨 받은 지적 약 280건을 전부 원문 줄과 대조해 채택/기각을 기록(`pilot-review.md`, `batch-*-review.md`). 채택 약 130건을 초안에 반영.
- 묶음 사이 표기 통일: 십자궁/볼트, 열기구, 갑옷, 쪽배, 호킨스, 귀신 들린 여관, 아이버의 굽이, 땅딸보, 고르지오, 역장, 대격변, 마법 평의회 등(`glossary/terms.tsv`).

## 사투리·억양을 쓴 인물

| 말씨 | 인물 | 근거 |
|---|---|---|
| 경상도 | Ben, Rufus, Enrik | 원문의 ya/yer/ain't/nothin' 등 |
| 전라도 | Julia, Yorl | 원문의 방언 표기 |
| 충청도 | James, Pridgarm, William | 원문의 'as/'eard, fer/jest, purtiest 등 |
| 외국인 억양(음차·조사 생략) | Max, Martin, Ubermon, Gorn, Petroph, Loubet, Arturos | 원문의 이탈리아·독일·러시아·프랑스풍 표기 |
| 서툰 말 | Utomo, Papa, Mama, Valkadesh(가고일어를 배우기 전) | 원문의 깨진 문법 |
| 가고일 명사형 종결 | Beh_Lem, Bolesh, Caretaker, Draxinusom, Naxatilor, Valkadesh, Farmer_Krill, Farmer_Nash, 가고일 장인들 | 원문의 To 부정사 문장 |

## 확인이 남은 것

1. 게임 원본 스크립트로 확인할 줄: Andrea 291행 키워드 `chan`(누구를 가리키는지), Horance 의 `tubl`, `relt,rent`, 머리말이 뒤바뀐 듯한 곳(Ben 45~62, Dezana·Isabella 첫 방문/이후 방문, Budo 158~164, Gwenneth 78·82, Goodscrafter 22, Lord British 296/304 등). 번역은 원문에 적힌 대로 두었음.
2. 초상 메모(`profiles/_portrait_notes.tsv`)와 대사의 성별이 어긋난 쪽: Immanuelle, Sasha, Dorin, Leodon, Koranada. 번역은 대사를 따랐고, 초상 메모는 다시 보아야 함.
3. 원문 위키의 흠(오타, 따옴표 누락, 내용이 두 번 실린 Smith·Lawrence, 깨진 자리표시자 등)은 고치지 않고 같은 모양으로 둠. 목록은 각 초안 끝의 `# 원문 흠` 주석.
4. 파랑 표시 범위: 지침은 조사·어미를 밖에 두지만 한 글자 어간(예: 큰, 추한)은 통째로 표시한 곳이 있음.
5. 기존 16쪽: `existing-16-review.md` 의 A 항목 35건을 `translated/` 사본에 반영함(2026-12-24, `tools/apply_existing_fixes.py`). 초안이 있는 쪽을 다시 build 하면 이 스크립트도 다시 돌려야 함. B(표기 통일: 사원→성소, 마이녹→미녹 등)는 미반영. `translated/` 에는 이제 200쪽이 모두 있음(Chuckles, Kenneth, Ariana, Matt, Guard, Ed 는 원문 그대로).
6. 위키 게시: 2026-12-28 에 194쪽을 올림(내용이 원문과 같은 6쪽은 제외). 게시 뒤 200쪽 모두 `translated/` 와 일치. 판 번호는 `wiki-publish-log.tsv`.
