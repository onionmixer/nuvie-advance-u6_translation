# 묶음 1~3 (30쪽) codex 교차검토 판정

- 검토: codex(gpt-6.2-sol, medium), 2026-12-24. 회신 원문은 `work/review-raw-batch-01~03.md`.
- 검증 방법: 지적된 줄마다 `translated/<Page>.wiki` 의 영어 줄(n-2)과 한국어 줄(n)을 직접 뽑아 대조(머리말·앞뒤 문맥 포함). 인용된 영어·한국어 문장은 전건 파일과 일치함을 확인.
- 수정은 `drafts/` 에 하고 build 로 재조립(errors 0).

## 채택(수정함)

| 쪽:줄 | 문제 | 고친 내용 |
|---|---|---|
| Gwenneth 293 | embarrass him 의 주체가 빠짐 | 제가 스승님을 민망하게 해 드릴지도 |
| Max 57·110 | "그 녀석 열었을 때" 가 누가 여는 말로 읽힘 | 그 녀석 열려 있을 때 |
| Max 81 | 몸무게로 읽힘 | 당신 짐 너무 무거워져요 |
| Max 150 | She'sa done 은 거래 끝 | 다 됐어요! |
| Daver 90 | 하게체가 해체로 내려감(관용구 지적은 기각: just 키워드 말장난 때문에 "공정" 유지) | 못했네 |
| Daver 112 | till all hours = 밤늦도록 | 밤늦도록 나다니며 |
| Tiberius 216 | 부활 분기의 fallen comrade | 숨진 동료 |
| Arty 41 | know of = 들어서 앎 | 이 사람 이야기는 들어서 알고 있습니다 |
| Arty 20·207 | ale 용어 | 맥주 |
| Lynn 54 | fletcher 용어 | 화살 장인 |
| Kytyn 197 | flush with the ground | 지면과 같은 높이가 되도록 |
| Kytyn 29 | 말장난 풀이가 과함(부분채택: 원어 병기는 유지, Perhaps 의 짐작 말투로 줄임) | 새끼 고양이(kitten) 같은 이름이라 그런지, 제가 새를 좋아하나 봐요 |
| Mariah 93 | newest ≠ 막내 | 가장 새로 들어온 회원 |
| Mariah 273 | come with ≠ 이끌고 | 전사의 무리와 함께 |
| Thariand 60 | Somebody ≠ 누구든 | 거기 누군가는 |
| Ephemerides 205 | earth 가 지면으로 읽힘(부분채택) | 해와 우리 세상 |
| Xiao 241·267·285 | Council of Wizards 용어 | 마법 평의회 |
| Aganar 168 | 하게체 화자의 해체 | 모르겠단 말일세 |
| Manrel 142 | 직접 묻는 줄의 해체 | 아니겠소? |
| Penumbra 270 | once too often | 진실을 너무 자주 입에 올렸고 |
| Derydlus 28 | 점을 보다/치다 | 점은 벌써 봤소? |
| Zellivan 87 | no man(노만) 말장난이 성립 안 함 | 우승한 사내는 '없었다(no man)'고나 할까 |
| Zellivan 127 | din ≠ 함성 | 전투의 소란 |
| Nomaan 332 | grip unsteady | 손아귀가 좀 흔들렸지요 |
| Stelnar 170 | 하오체 화자의 해체 | 그걸로 끝이오 |
| Van_Kellian 111 | disdains 의 뜻이 약함(부분채택, 노랫말 길이 유지) | 말 건네는 것조차 마다하건만 |
| Van_Kellian 90 | rolls his eyes | 어이없다는 듯 눈을 굴리며 |

## 기각

| 쪽:줄 | codex 지적 | 기각 근거 |
|---|---|---|
| Gwenneth 255 | strike you 의 목적어 누락 | 한국어에서 목적어 생략이 자연스럽고 뜻이 같음 |
| Daver 42 | time 빨강(times)과 파랑 시간(hour)이 다른 낱말 | time 머리말(Daver.wiki 67행)의 답이 "가게를 하는 사람들에게 특히 중요하지…언제 문을 열고" 로 시각 이야기라 파랑 "시간" 이 입력 유도로 맞음 |
| Daver 64 | start this hourglass | "세워 놓고" 로 뜻 전달됨 |
| Efram 66, Maldric 105·201·232, Dargoth 28, Manrel 82, Derydlus 41 | 하오체 속의 -지/-군/-더라 | 혼잣말·감탄의 -지/-군은 하오체 화자에게 자연스러움. 상대에게 직접 묻거나 단언하는 줄만 고침(위 채택 참조) |
| Rufus 121·139, Nema 80, Cullen 62·71, Stelnar 154, Rob 68, Nomaan 285, Zellivan 179, Xiao 112 | 빨강 낱말과 파랑 낱말의 품사·범위 차이 | 파랑은 같은 화제의 입력 유도 낱말이면 됨(PLAN 5.3). 머리말 낱말과 글자가 일치함을 확인 |
| Nema 203 | committed = 정신병원 | 브리타니아에 없는 시설. "가둬 둬야" 로 뜻 전달 |
| Tiberius 266 | the fallen | 같은 문장의 "부활" 로 죽은 이임이 분명 |
| Terri 181 | 둘째 crown 의 빨강 | 도구의 빨강 제외가 줄 단위라 첫째 crown 까지 빠짐. 그대로 둠(알려진 한계) |
| Kytyn 65 | curator = 큐레이터 | Terri 쪽 "She runs the museum" 과 맞춰 "관장" 유지 |
| Maldric 179 | romance = 연애 | "낭만을 나눌 곳" 으로 뜻 전달 |
| Maldric 241 | 소문 덧붙임 | heard about 의 자연스러운 번역 |
| Ephemerides 311·126 | glassblower, tide 표시 | 뜻 전달됨. 총칭 "조수" 에 파랑이 있어 유도 충분 |
| Dargoth 249 | poison ivy | "옻독" 으로 충분 |
| Manrel 100 | liability ≠ 독주 | Libation/liability 말장난을 약주/독주로 살린 것 |
| Nomaan 56 | ammunition = 탄약 | 중세 배경에 "탄약" 이 어색. "화살류" 유지 |

문제 없음으로 온 쪽: Peyton, Fyodor, Wilbur(검토자가 지적하지 않았을 뿐, 별도 정독은 7단계 일관성 점검에서).
