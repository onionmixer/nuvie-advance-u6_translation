# 계획 교차검토 1 (codex, 2026-12-24) — 판정표

| # | codex 주장 | 내 검증 | 판정 |
|---|---|---|---|
| 1 | 왕복 시험은 화자·분기 오판을 못 잡는다. Sherry 21행은 듀프레 발화, 25행은 화자 표기 없이 이어짐 | Sherry.wiki 21·25행을 열어 확인(21 `says Dupre.`, 25 `"Methinks you're starting…"`) | 채택: 화자는 명시된 경우만, 나머지 미확정 → 4단계 사람 판정, 10쪽 기대값 대조 |
| 2 | Gwenno 합류·작별 장면에 이올로가 나오나 조건 표기가 없다. Ultima Codex 는 이올로 동행 시 대사로 설명 | Gwenno.wiki 62~70·99행 확인(조건 머리말 없음). Ultima Codex Gwenno 문서를 curl 로 열어 확인: 해당 서술 있음 | 채택: converse.a/b 대조를 선택에서 "불분명한 줄은 필수" 로 |
| 3 | 기존 번역에 끊긴 줄(Lord British 68/70행)과 누락(Geoffrey 32/34행 "ten")이 있는데 고칠 절차가 없다 | 두 파일 해당 줄 확인(70행 `나와서는` 에서 끊김, 34행 `분대 하나`) | 채택: 기존 16쪽 줄 단위 검토와 수정안 보고 추가 |
| 4 | 키워드 1:1 강제는 실제 구조와 충돌(Sherry `squi,nitt,fibl` ↔ `찍,찌기릭`, Compassion 의 만트라는 본문에 `<Mantra>`) | Sherry.wiki 39·41행, Compassion.wiki 42~48행 확인 | 채택: 강제에서 경고로, 입력 토큰과 본문 낱말 구분 |
| 5 | 빨강 span 을 넣으면 "영어 줄 불변" 검사 기준이 없다. Gwenno 107행 `@traditions` | Gwenno.wiki 107행 확인. `@낱말` 은 14쪽 14회(verify_review1.py) | 채택: span 만 걷어 낸 뒤 바이트 비교, `@` 보존 |
| 6 | 줄 단위 따옴표 검사는 여러 줄 대사를 오류로 잡는다(Matt 29~33행). Dupre 99행은 진짜 원문 흠 | Matt.wiki 29·33행 확인. Dupre 의 닫는 따옴표 누락은 0단계에서 본 원문과 일치 | 채택: 블록 단위 검사 + 예외 목록 |
| 7 | 자리표시자 변형과 역할 누락: Anya `[Time of Day]`, Arty 의 `<NPC Name>`·`<Character Name>`·`#` | Anya.wiki 29행, Arty.wiki 73·79행 확인. `[Time of Day]` 1회, `#` 127줄 51쪽 | 채택: 대응표에 변형 포함, 다중 자리표시자 줄은 눈으로 확인 |
| 수치 | 200/16/8/174 일치. 빨강·파랑은 16쪽 중 12쪽뿐. `<성별>` 11회 5쪽. "완역" 은 짝 확인이 아님 | verify_review1.py 로 재집계: 빨강·파랑 없는 쪽 Geoffrey·Matt·Nystul·Wisp, `<성별>` 11회 5쪽 | 채택: 1절 정정(내 서술이 틀렸던 곳) |
| 수치 | 표제 형식이 예시와 공백까지 같은 것은 15쪽(Dupre 는 공백 있음) | Dupre.wiki 3행의 공백은 확인. "15쪽" 수는 재집계하지 않음 | 미검증(계획에 영향 없음, 계획서에 옮기지 않음) |
| 웹 | 웹 접근 가능. Sherry: 성에 사는 말하는 생쥐, 치즈로 합류, Sword and Keg 의 용맹의 룬 회수 | wiki.ultimacodex.com/wiki/Sherry_the_Mouse 를 curl 로 열어 치즈·룬·Sword and Keg 서술 확인 | 사실. 3단계 진행 가능 |
| 웹 | `/wiki/Sherry` 는 robots.txt 로 막힘 | 확인하지 않음 | 미검증(영향 없음) |
