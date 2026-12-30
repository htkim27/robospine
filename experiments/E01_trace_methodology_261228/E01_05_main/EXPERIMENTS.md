# E01_05. 원본 검색과 NexusSum 요약의 본 비교

## 목적

E01의 RQ1–RQ3에 답한다. 어떤 형태의 경험이 새 태스크에 도움이 되는지, 그리고 NexusSum의 구조가 단순한 요약보다 나은지 확인한다.

## RQ

- **RQ1**: B, C, D, E가 A보다 높은가?
- **RQ2**: 토큰 예산이 같을 때 B와 C 중 어느 쪽이 높은가?
- **RQ3**: C가 E보다 높은가?

## 방법

- **설정**: 모델은 `gemini-4-neon`(effort low)이고 `agy`로 실행한다. 한도는 HexaShell 기본값이다(composite는 답변 100번, atomic은 60번, 120분). HexaShell의 태스크별 스킬은 끄고 SAM 3는 켠다. 모델, 토큰 예산, 검색, 요약 방법은 E01_04에서 고정한 것을 바꾸지 않고 쓴다.
- **규모**: 태스크 10개 × 시드 5개 × 조건 5개 = 250회. 처음에는 시드 30개(1,500회)로 계획했다가 실행 전에 비용 때문에 줄였다 (2026-12-30).
- **조건**: A–D는 E01_04와 같고, E_simple은 같은 기록을 같은 지시문으로 한 번에 요약해 같은 길이로 만든 것이다.

조건 D의 짝:

| 테스트 태스크 | 조건 D에 넣을 atomic 태스크 |
|---|---|
| KettleBoiling | PickPlaceCounterToStove, TurnOffStove |
| PrepareCoffee | CoffeeSetupMug, TurnOnMicrowave |
| SteamInMicrowave | PickPlaceSinkToCounter, TurnOnMicrowave |
| PreSoakPan | TurnOnSinkFaucet, PickPlaceSinkToCounter |
| DeliverStraw | PickPlaceDrawerToCounter, OpenDrawer |
| WaffleReheat | TurnOnMicrowave, OpenCabinet |
| WashLettuce | TurnOnSinkFaucet, PickPlaceSinkToCounter |
| LoadDishwasher | SlideDishwasherRack, PickPlaceCounterToCabinet |
| GetToastedBread | PickPlaceToasterToCounter |
| ArrangeTea | PickPlaceCounterToCabinet, CoffeeSetupMug |

- **판정**: 주 비교는 C 대 B 하나다. C 대 E와 각 조건 대 A는 보조 비교이며 Holm 방법으로 보정한다. 태스크마다 난이도가 다르므로 태스크 단위 bootstrap 신뢰구간도 함께 보고한다.
- **순서**: A(경험 없음) 50회를 먼저 돌린다 (2026-12-30 결정). A에는 E01_04에서 정할 것이 없기 때문이다. B–E는 방법을 커밋한 뒤에 돌린다. A의 결과를 보고 태스크나 시드를 바꾸거나 빼지 않고, B–E의 검색과 요약 방법을 이 태스크들에 맞춰 고치지 않는다. A와 B–E를 돌리는 때가 달라서, 그사이 제공사가 모델을 바꾸면 그 차이가 섞일 수 있다. B–E를 돌릴 때 A의 일부를 다시 돌려 확인할지는 그때 정한다.
- **중간에 멈추지 않는다**: 결과를 보고 표본을 늘리거나 줄이지 않는다. 시스템 오류로 끝난 실행만 다시 한다.
- **후속**: 관련 없는 기록을 넣는 대조, 기록 수(6 → 12 → 18개 태스크), F(NexusSum + 원본), composite 기록에서 composite로의 전이는 이 결과를 본 뒤 별도 하위 실험으로 만든다.

## 벤치마크

RoboCasa365 composite 태스크 10개(seen 8개, unseen 2개), `pretrain50`의 test 시드 20–24. 이 시드는 앞선 하위 실험에서 한 번도 쓰지 않는다.

## 지표

- **주 지표**: 짝지은 성공률 차이. 비교마다 50쌍이다. 불일치 비율이 25%일 때 20pp 차이는 약 80%의 확률로, 10pp 차이는 약 20%의 확률로만 찾는다 (McNemar 정확 검정, 유의수준 5%, 모의실험). 유의하지 않은 결과를 "차이가 없다"로 해석하지 않고, 차이의 크기와 신뢰구간을 보고한다.
- **비용**: 에피소드의 토큰과 시간, 여기에 기록 수집과 요약 생성 비용을 더한 합계.
- **부작용**: 기록 속 좌표를 새 장면에서 그대로 쓴 횟수, 경험을 넣은 뒤 오히려 실패한 짝의 수.

## 결과

<!-- results:begin (exp report writes this block) -->
반영된 실행 0/250개, 전체 시도 0개 (시스템 오류·중단 0개, 예비 0개).
<!-- results:end -->

(작성 전)

## 결론

(작성 전)

## 한계

(작성 전)
