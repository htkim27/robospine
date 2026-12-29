# E01_06. claude -p로 Opus 5.6을 돌릴 수 있는가

## 목적

`agy`로 Gemini를 돌린 것처럼 Claude Code(`claude -p`)로 Opus 5.6이 HexaShell을 조종할 수 있는지, 기록(trace)이 같은 형식으로 남는지 확인한다. Neon이 성공 기록을 거의 내지 못한 태스크를 이 방법으로 보강할 수 있는지 판단할 재료도 얻는다.

## RQ

- 에피소드가 시스템 오류 없이 끝까지 돌고, 생각과 글, 코드, 결과, 사진, 토큰이 `trace.json`에 모두 남는가?
- 에피소드 하나에 Claude Pro의 5시간 한도와 주간 한도가 얼마나 줄어드는가?

## 방법

- **설정**: 모델은 `claude-opus-5-6`(effort low)이고 `claude -p`로 실행한다. 한도는 HexaShell 기본값이다(atomic은 답변 60번, 120분). HexaShell의 태스크별 스킬은 끄고 SAM 3는 켠다. E01_03과 같다.
- **`agy` 실행과 다른 점**: `agy`는 셸 명령 `./robot`으로 코드를 보내고 사진 파일을 따로 연다. Claude에는 HexaShell의 도구 `python`과 `finish`를 그대로 주고 사진을 결과에 붙여 준다. 셸과 파일 도구는 없다. 그래서 두 모델의 차이에는 연결 방법의 차이가 섞인다.
- **격리**: 빈 홈 폴더에서 실행한다. 벤치마크 코드, 이전 기록, 사용자의 Claude 설정과 메모리는 보이지 않는다.
- **조건**: `none` 하나. 이전 경험은 주지 않는다.
- **규모**: 태스크 3개 × 시드 1개 = 3회. 2개씩 동시에 돌린다.
- **태스크와 시드를 고른 이유**: E01_03에서 Neon이 시드 0과 1에서 모두 실패한 태스크 3개다. 시드는 Neon이 실패한 0을 쓴다.

3회가 모두 `ok`로 끝나고 `trace.json`에 빠진 것이 없으면 연결이 된 것으로 본다. 성공 수는 3회로 판단할 수 없으므로 기준으로 삼지 않는다. Neon이 실패한 시드만 골랐기 때문에 여기서 나온 성공률을 Neon과 비교하지 않는다.

## 벤치마크

RoboCasa365 atomic 태스크 3개(CloseToasterOvenDoor, CoffeeSetupMug, TurnOnMicrowave), `pretrain50`의 learn 시드 0.

## 지표

실행 상태, 기록에 빠진 항목, 토큰, 시간, 한도 사용률의 변화. 성공 여부는 참고로 적는다.

## 결과

<!-- results:begin (exp report writes this block) -->
<!-- results:end -->

(작성 전)

## 결론

(작성 전)

## 한계

(작성 전)
