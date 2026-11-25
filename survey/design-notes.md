# 설계 노트 (근거 아님)

아카이브 기준에는 못 미치지만 **우리 하네스 설계에 쓸 만한 구체적 메커니즘**을 축별로 모은다. 출처는 레포, 벤더 자료, 실험 없는 논문, 스크리닝만 한 논문이다. `survey-triage` 스킬이 갱신한다.

> 이 파일의 행은 **근거가 아니다.** 성능 수치를 적지 않고, `README.md`나 `synthesis.md`의 주장에 쓰지 않는다. 근거가 생기면(통제 비교) candidates → harnesses로 격상 검토.

- 한 행에 메커니즘 하나. 시스템 설명이 아니라 "무엇을 어떻게 하는가"를 쓴다.
- 같은 아이디어가 여러 출처에 나오면 한 행에 출처를 덧붙인다.
- **종류**: `repo` / `vendor` / `paper-no-eval` / `paper-screened`. **우리 쪽 쓰임**: core 후보 / plugin 후보 / eval infra / 실험 아이디어

## action

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|

## exec

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|

## percep

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|

## memory

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|
| 정책 선택용 라우트 메모리: 태스크별로 개발 롤아웃의 정책별 성공률과 스텝 수 표를 두고, 에피소드 시작 시 표로 실행기를 고른다 (모델 호출 없음) | [REA](https://arxiv.org/abs/2610.42053) | paper-screened | 2026-10-30 | plugin 후보 (subpolicy와 함께, 연습 필요) | abs+ |

## verify

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|
| 읽기 전용 진단 도구 하나로 내비게이션, 제어기, 모션 플래너, SLAM 상태를 한 번에 점검해 "왜 안 움직이는지"를 반환 | [ros2_doctor_mcp](https://github.com/darshmenon/ros2_doctor_mcp) | repo | 2026-11-20 | plugin 후보 (실물 복구) | found |
| 정책이 청크를 내면 에이전트가 앞부분 몇 스텝만 승인하거나, 일부만 고치거나, 하위 태스크를 넘겨받는 3단 승인 인터페이스 | [Reasoning on Call](https://arxiv.org/abs/2611.26341) | paper-screened | 2026-11-19 | plugin 후보 (subpolicy) | abs+ |

## concur

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|
| 에이전트가 정책 실행 중 인터럽트 조건을 Python 함수로 직접 써서 제어 주기마다 돌린다. 샌드박스(표준 수학 모듈만), 코드 길이 상한, 검사당 VLM 질의 수 / 토큰 / 시간 상한. 조건이 서면 정책을 청크 중간에 멈춘다 | [Tripwire](https://arxiv.org/abs/2611.27182) | paper-screened | 2026-11-20 | plugin 후보 (concur, safety). 전체 검토 대기 | abs+ |
| 제어 그룹(팔 + 그리퍼, 몸통 + 베이스)마다 독립 에이전트 루프를 두고 명령 소유권을 배타적으로 넘긴다. 새 소유자는 행동 전에 물리 피드백을 확인 | [ACAP](https://arxiv.org/abs/2611.31205) | paper-screened | 2026-11-23 | plugin 후보 (다중 팔 / 이동 조작). 전체 검토 대기 | abs+ |

## safety

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|
| 모든 모션을 MuJoCo 모델에서 먼저 실행해 보고 통과한 것만 실물로 보내는 MCP 서버 | [roarm-mcp](https://github.com/SamKo88927/roarm-mcp), [mjguard](https://github.com/SamKo88927/mjguard), [robot-motion-replay](https://github.com/dyqq03/robot-motion-replay) | repo | 2026-11-25 | core 후보 (Auriga 진입 게이트의 실물판) | found |
| LLM은 구조화된 계획만 쓰고, 장비 명령(프로토콜)은 검증된 코드가 계획에서 생성한다. 모델이 장비를 직접 다루지 않는다 | [llm-liquid-handler](https://github.com/kawtar-bellamine/llm-liquid-handler) | repo | 2026-11-22 | core 후보 (위험 장비) | found |
| 시뮬레이션 우선 런타임: 계획은 스킬 조합, 안전 한계 위반 시 사람에게 에스컬레이션, 모든 실행을 재생 가능한 로그로 남김 | [spingi](https://github.com/ceccode/spingi) | repo | 2026-10-03 | plugin 후보 | found |
| 계획 단계에서 장애물을 바운딩 박스로 놓고 경로 후보를 그려 미리 검증, 불가능하면 재계획한 뒤에만 실행. 접촉 위치도 장애물을 피해 고른다 | [SafeHarness](https://arxiv.org/abs/2609.20822) | paper-screened | 2026-09-17 | plugin 후보 (충돌 회피) | abs |

## subpolicy

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|

## cost

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|

## eval

| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
|---|---|---|---|---|---|
| 같은 위험 요청을 텍스트 / 코드 / EEF / 관절 인터페이스로 각각 주고 거부율을 비교하는 안전 평가 | [Refuses in Chat, Complies with Arms](https://arxiv.org/abs/2610.14043) | paper-screened | 2026-10-03 | eval infra (안전 축 실험 설계) | abs+ |
| 감독 링크가 끊긴 상황에서 에이전트가 운영 규칙을 지키고 정직하게 보고하는지 시험 | [oversight-dropout](https://github.com/autonomy-oversight/oversight-dropout) | repo | 2026-11-24 | eval infra | found |
