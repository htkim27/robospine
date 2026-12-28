# E01_03. atomic 태스크에서 실행 기록을 모은다

## 목적

뒤의 모든 조건이 같이 쓸 실행 기록 90개를 모으고, 요약과 검색에 쓸 형태로 고정한다.

## RQ

- 기록 하나의 길이는 토큰으로 얼마인가? 이 값으로 E01_04의 토큰 예산을 정한다.
- 태스크마다 성공한 기록과 실패한 기록이 얼마나 나오는가?

## 방법

- **설정**: 모델은 `gemini-4-neon`(effort low)이고 `agy`로 실행한다. 한도는 HexaShell 기본값이다(composite는 답변 100번, atomic은 60번, 120분). HexaShell의 태스크별 스킬은 끄고 SAM 3는 켠다. E01_02에서 정한 모델과 effort를 그대로 쓴다.
- **조건**: `none` 하나. 기록을 모으는 동안에는 이전 경험을 보여 주지 않는다.
- **규모**: 태스크 18개 × 시드 5개 = 90회. 실패한 기록도 버리지 않는다.
- **기록에 남길 것**: 얻을 수 있는 것 전부. 생각, 글, 코드, 결과, 오류, 본 사진, 동작, 스텝별 상태를 골라내지 않고 원문 그대로 담는다. 형식은 [E01 문서](../EXPERIMENTS.md)의 "실행 기록의 내용"을 따른다.
- **실행**: E01_02와 같이 에피소드 3개를 동시에 돌리고 `agy` 한도에 맞춰 기다린다.
- **고정**: 수집이 끝나면 반영된 실행의 `trace.json`과 `trace.md` 90개씩을 파일 하나로 묶고 해시를 이 문서에 적는다. 그 뒤로는 바꾸지 않는다.

기록을 다시 모으는 것은 시스템 오류로 끝난 경우뿐이다. 성공률이 낮다는 이유로 다시 모으지 않는다.

## 벤치마크

RoboCasa365의 atomic seen 태스크 18개 전체, `pretrain50`의 learn 시드 0–4. 테스트에 쓰는 composite 태스크와 시드는 들어 있지 않다.

## 지표

태스크별 성공 수, 기록 길이(토큰, 중앙값과 최댓값), 시간과 토큰 합계(경험을 만드는 비용으로 E01_05에 보고한다).

## 결과

<!-- results:begin (exp report writes this block) -->
반영된 실행 12/90개, 전체 시도 15개 (시스템 오류·중단 3개, 예비 0개).

| 조건 | 성공 | 성공률 (95% CI) | 스텝 중앙값 | 셀 중앙값 | 시간 중앙값 (초) | 새 입력 토큰 평균 | 캐시 토큰 평균 | 출력 토큰 평균 |
|---|---|---|---|---|---|---|---|---|
| none | 9/12 | 75.0% (47–91) | 340 | 10 | 152 | 63,012 | 488,120 | 6,355 |

| 태스크 | none |
|---|---|
| CloseBlenderLid | 1/1 |
| CloseFridge | 1/1 |
| CloseToasterOvenDoor | 0/1 |
| CoffeeSetupMug | 0/1 |
| NavigateKitchen | 0/1 |
| OpenCabinet | 1/1 |
| OpenDrawer | 1/1 |
| OpenStandMixerHead | 1/1 |
| PickPlaceCounterToCabinet | 1/1 |
| PickPlaceCounterToStove | 1/1 |
| PickPlaceDrawerToCounter | 1/1 |
| PickPlaceSinkToCounter | 1/1 |
| PickPlaceToasterToCounter | 0/0 |
| SlideDishwasherRack | 0/0 |
| TurnOffStove | 0/0 |
| TurnOnElectricKettle | 0/0 |
| TurnOnMicrowave | 0/0 |
| TurnOnSinkFaucet | 0/0 |
<!-- results:end -->

(작성 전)

## 결론

(작성 전)

## 한계

(작성 전)
