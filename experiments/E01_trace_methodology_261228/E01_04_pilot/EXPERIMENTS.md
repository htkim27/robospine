# E01_04. 가장 좋은 기록은 도움이 되는가 (파일럿)

## 목적

큰 비용을 쓰기 전에, 기록을 주는 것이 도움이 될 가능성이 있는지 작은 규모로 확인한다. 넣는 코드와 토큰 예산도 여기서 고정한다.

## RQ

- 사람이 고른 관련 기록(D)은 경험이 없을 때(A)보다 나은가?
- 원본 검색(B)과 NexusSum(C)은 D에 얼마나 가까운가?

## 방법

- **설정**: 모델은 `gemini-4-neon`(effort low)이고 `agy`로 실행한다. 한도는 HexaShell 기본값이다(composite는 답변 100번, atomic은 60번, 120분). HexaShell의 태스크별 스킬은 끄고 SAM 3는 켠다.
- **규모**: 태스크 4개 × 시드 10개 × 조건 4개 = 160회. 같은 태스크와 시드로 네 조건을 이어서 실행한다.

| 조건 | 태스크 카드의 "Notes for this task"에 넣는 것 |
|---|---|
| A_none | 없음 |
| B_raw | 테스트 태스크의 지시문으로 검색한 원본 기록(`trace.md` 그대로) |
| C_nexussum | 기록 90개 전체의 NexusSum 요약. 모든 태스크에 같은 문서를 넣는다 |
| D_oracle | 아래 표에서 사람이 고른 태스크의 원본 기록 |

조건 D의 짝은 태스크 설명을 읽고 필요한 동작이 겹치는 것으로 골랐다.

| 테스트 태스크 | 조건 D에 넣을 atomic 태스크 |
|---|---|
| SearingMeat | PickPlaceCounterToStove, TurnOffStove |
| HeatKebabSandwich | CloseToasterOvenDoor, TurnOffStove |
| StackBowlsCabinet | PickPlaceCounterToCabinet |
| RinseSinkBasin | TurnOnSinkFaucet |

- A는 E01_02의 결과를 가져다 쓰지 않고 새로 실행한다. E01_02는 30–70%라서 통과한 결과이므로 그대로 쓰면 비교가 치우친다.
- **중단 기준**: D의 성공 수가 A보다 많지 않으면 E01_05를 하지 않는다. 40쌍으로는 큰 차이만 통계적으로 확인되므로, 이 기준은 유의성 판정이 아니라 진행 여부를 정하는 규칙이다.

실행 전에 이 문서에 확정해야 할 것:

1. 토큰 예산. E01_03에서 잰 길이로 정하고 B, C, D에 똑같이 적용한다.
2. 검색 방법. 제안은 지시문 임베딩의 유사도로 태스크를 고르고, 예산이 찰 때까지 성공한 기록부터 넣는 것이다.
3. NexusSum의 청크 크기, 목표 길이, 요약에 쓸 모델과 지시문.

## 벤치마크

E01_02와 같은 composite 태스크 4개, validation 시드 10–19.

## 지표

A와 짝지은 성공률 차이, 조건별 성공률, 스텝, 시간, 토큰, 기록 속 좌표를 그대로 쓴 횟수.

## 결과

<!-- results:begin (exp report writes this block) -->
반영된 실행 0/160개, 전체 시도 0개 (시스템 오류·중단 0개, 예비 0개).
<!-- results:end -->

(작성 전)

## 결론

(작성 전)

## 한계

(작성 전)
