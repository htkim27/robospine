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
반영된 실행 90/90개, 전체 시도 93개 (시스템 오류·중단 3개, 예비 0개).

| 조건 | 성공 | 성공률 (95% CI) | 스텝 중앙값 | 셀 중앙값 | 시간 중앙값 (초) | 새 입력 토큰 평균 | 캐시 토큰 평균 | 출력 토큰 평균 |
|---|---|---|---|---|---|---|---|---|
| none | 53/90 | 58.9% (49–68) | 441 | 10 | 165 | 70,034 | 621,247 | 8,155 |

| 태스크 | none |
|---|---|
| CloseBlenderLid | 3/5 |
| CloseFridge | 4/5 |
| CloseToasterOvenDoor | 2/5 |
| CoffeeSetupMug | 1/5 |
| NavigateKitchen | 4/5 |
| OpenCabinet | 1/5 |
| OpenDrawer | 2/5 |
| OpenStandMixerHead | 3/5 |
| PickPlaceCounterToCabinet | 5/5 |
| PickPlaceCounterToStove | 5/5 |
| PickPlaceDrawerToCounter | 2/5 |
| PickPlaceSinkToCounter | 5/5 |
| PickPlaceToasterToCounter | 4/5 |
| SlideDishwasherRack | 2/5 |
| TurnOffStove | 4/5 |
| TurnOnElectricKettle | 5/5 |
| TurnOnMicrowave | 0/5 |
| TurnOnSinkFaucet | 1/5 |
<!-- results:end -->

**태스크 18개 중 17개에서 성공 기록이 나왔다.** TurnOnMicrowave만 0/5다. CoffeeSetupMug, OpenCabinet, TurnOnSinkFaucet은 성공 기록이 하나씩뿐이다.

**실패의 대부분은 스텝이 모자란 것이다.** 실패 37회 가운데 34회는 스텝 한도의 85% 이상을 쓴 뒤 끝났다. 나머지는 CoffeeSetupMug 시드 0, 3(컵을 바닥에 떨어뜨렸다)과 CloseBlenderLid 시드 1(뚜껑을 조리대 밖으로 떨어뜨렸다)이다. 마지막 보고를 남긴 TurnOnMicrowave 실행 4회는 모두 시작 버튼을 찾아 여러 번 눌렀지만 켜지지 않았다고 적었다.

**기록의 길이** (`trace.md`, o200k_base 토큰 수. Gemini의 토큰 수와는 다르다)

| 기록 | 개수 | 중앙값 | 최댓값 | 합계 |
|---|---|---|---|---|
| 성공 | 53 | 3,412 | 8,914 | 200,454 |
| 실패 | 37 | 7,241 | 12,395 | 270,801 |
| 전체 | 90 | 4,602 | 12,395 | 471,255 |

**생각이 빠진 답변**: 답변 944개 가운데 141개(15%)는 제공사가 생각을 보내지 않았다. 각 기록의 `missing`에 적혀 있다.

**비용**: API 단가(입력 $3, 캐시 $0.15, 출력 $15 / 100만 토큰)로 환산하면 90회에 $38.3이다. 에피소드 시간의 합은 4.5시간이다.

**고정한 묶음**: `traces.tar.gz` (90개, 4.4 MB), sha256 `61ce498732d6ea6a626ee592805c51e029e3bb3de9f5a634bde49bc81a33545f`. 기록마다의 길이와 해시는 `traces.csv`에 있다.

## 결론

- 성공 기록 하나의 중앙값은 약 3,400토큰, 가장 긴 것은 약 8,900토큰이다. E01_04의 토큰 예산은 이 값에서 정한다.
- 성공 53개, 실패 37개다. 이 묶음만 쓰면 TurnOnMicrowave와 짝지은 테스트 태스크(E01_05의 PrepareCoffee, SteamInMicrowave, WaffleReheat)는 조건 D에 전자레인지의 성공 기록을 넣을 수 없다.

## 한계

- 태스크마다 5회뿐이라 태스크별 성공률은 정확하지 않다. 기록을 모으는 실험이지 성능을 재는 실험이 아니다.
- 실패 원인은 스텝 수와 모델의 마지막 보고로 나눈 것이다. 보고가 실제와 다를 수 있다.
- 12회는 12월 29일 아침에, 78회는 그날 밤부터 실행했다. 그 사이에 설정은 바꾸지 않았다.
