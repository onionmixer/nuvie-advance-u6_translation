# nuvie-advance-u6_translation

The Korean translation of **Ultima VI: The False Prophet**, used by [nuvie-advance](https://github.com/onionmixer/nuvie-advance).

**Ultima VI**의 한국어 번역입니다. [nuvie-advance](https://github.com/onionmixer/nuvie-advance)의 한국어 글이 이 번역으로 만들어졌고,
위키의 [Ultima VI 대사집](http://u6script.onionmixer.net/wiki/Ultima6_main)에서도 읽을 수 있습니다.

게임을 하려면 이 저장소가 아니라 nuvie-advance를 받으세요. 번역은 이미 그 안에 들어 있습니다(`data/lang/ko/`).

## 들어 있는 것

| 자리 | 내용 |
|---|---|
| `translated/` | 대화 200쪽(인물 191, 미덕의 성소 8, 단일성의 사원 1). 영어 아래에 한국어가 있는 위키 글. 183쪽은 `drafts/`에서 만들어지므로 직접 고치지 않는다 |
| `drafts/` | 새로 번역한 183쪽의 초안. **번역을 고치는 곳**. 첫머리에 그 인물의 말투를 적었다 |
| `engine/` | 대화가 아닌 글: 게임의 메시지와 메뉴, 주문, 시작과 끝 장면 |
| `glossary/` | 용어, 이름, 문체 지침 |
| `source/` | 번역의 바탕이 된 위키 원문과 초상, 인물 조사 |
| `parsed/` | 원문을 줄마다 나눈 것(도구가 읽는다) |
| `profiles/`, `reports/` | 초상을 보고 적은 메모, 검토 기록 |
| `tools/` | 원문을 나누고, 초안을 조립하고, 위키에 올리는 스크립트(Python 3) |

책과 표지판의 번역은 위키의 [Ultima6 Books](http://u6script.onionmixer.net/wiki/Ultima6_Books)에 있습니다.

## 번역을 고치려면

1. `drafts/<쪽>.txt`를 고칩니다. 한 줄의 모양은 `원문의 줄 번호|한국어`이고, 파랗게 나올 키워드는 `{낱말}`로 적습니다.
2. 이 폴더에서 `python3 -I tools/build_page.py parsed drafts translated <쪽>`을 돌려 오류가 0인지 봅니다.
3. 성소 네 쪽(Compassion, Honesty, Justice, Valor)을 다시 만들었으면 `python3 -I tools/apply_existing_fixes.py`도 돌립니다.

말투와 표기는 [번역 지침](TRANSLATOR_GUIDE.md)과 [문체 지침](glossary/style-guide.md)을, 작업의 경과와 남은 일은 [PLAN.md](PLAN.md)를 보세요.
틀린 번역은 이 저장소의 Issues에 알려 주세요.

## 권리

Ultima VI의 원문과 그림의 권리는 그 소유자에게 있습니다. 이 번역은 팬이 만든 것이며 소유자와 관계가 없습니다.
