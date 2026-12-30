# Survey: LLM-driven Robot-Use Harnesses for Long-Horizon Tasks

## 목적

GPT-6 Astra 공개(2026-09, 날짜 1차 확인 필요) 이후 발표된 LLM/VLM 기반 robot-use 하네스를 **시간순**으로 정리한다.
각 하네스에 대해 다음 세 가지를 기록한다.

1. **무엇에 베팅했나**: 하네스의 설계 선택 (축별로, 도구·인자·한도·프롬프트까지)
2. **각 선택이 어떤 문제를 풀고, 효과가 실제로 분리되는가**: 비교마다 통제 등급 A / B / C / D
3. **무엇을 달성했고 우리는 무엇을 가져가나**: 벤치마크 성과와 코어 / 플러그인 후보

형식은 [`harnesses/_template.md`](harnesses/_template.md), 작성 절차와 톤은 `survey-write` 스킬(`.claude/skills/survey-write/SKILL.md`)을 따른다.

최종 관심사는 **long-horizon task를 가능하게 하는 하네스**다. 각 항목에서 long-horizon에 대한 기여와 한계를 따로 적는다.

## 포함 기준

이 프로젝트의 타깃은 **프런티어 모델(GPT-6 Astra급 이후)이 로봇을 직접 쓰는 하네스**다. 그래서 아카이브 항목을 두 층으로 나눈다.

| 층 | 기준 | 쓰임 |
|---|---|---|
| **core** | 프런티어 API 모델(Astra, Sol, Opus 5.x, Gemini 4 등)이 행동 경로의 상위 제어자이고, 학습 없이 하네스로 동작 | 프레임워크 기본값과 실험 설계의 직접 근거 |
| **transfer** | 오픈 / 파인튜닝 모델, 학습된 하위 정책 중심, LLM 루프 없는 방법 등. 아이디어는 하네스 계층으로 옮길 수 있음 | 플러그인 후보와 설계 원칙의 근거. 수치는 직접 비교하지 않음 |

- LLM/VLM이 로봇 행동 경로의 상위 제어자 역할을 하는 하네스, 또는 그런 하네스를 통제 실험하는 연구
- 1차 출처(arXiv, 공식 레포, 공식 프로젝트 페이지)가 있는 것
- Astra 이전 작업은 계보 이해에 필요한 경우 `precursor`로 표시해 포함
- 벤치마크, 평가 프레임워크, 다른 서베이는 `context`로 따로 표시

## 제외 / 비중 축소

- 하네스 구조를 공개하지 않은 헤드라인 기사, SNS, 2차 요약
- 벤더 블로그는 포함하되 `vendor`로 표시하고 수치를 근거로 쓰지 않음

## 검증 상태 표기

| 표기 | 의미 |
|---|---|
| `found` | 검색으로 존재만 확인 |
| `abs` | arXiv 초록 / 프로젝트 페이지 확인 |
| `full` | 본문 확인, 아키텍처와 수치를 표/페이지 단위로 대조 |
| `full*` | 본문은 원문으로 확인, 일부 부록은 요약으로만 확인 (각 파일에 범위 명시) |
| `abs+` | 초록 / 레포 README 수준 + 다른 논문의 1차 인용으로 보강 |

## 파일 구조

- [`candidates.md`](candidates.md): **아카이브 판단 기준**과 아카이브되지 않은 후보 (격하 / 스크리닝 / 미검증, 사유 포함)
- [`synthesis.md`](synthesis.md): 시스템을 가로지르는 long-horizon 패턴과 프레임워크 함의
- [`design-notes.md`](design-notes.md): 아카이브 기준 미달 출처에서 모은 **설계 메커니즘** (근거 아님, `survey-triage`가 갱신)
- [`ecosystem.md`](ecosystem.md): GitHub / awesome 리스트 / 벤더의 **생태계 신호** (근거 아님, `survey-watch`와 `survey-trend`가 갱신)
- [`watch-log.md`](watch-log.md): `survey-watch` / `survey-trend` 실행 기록 (다음 실행의 `--since`와 `trend-cursor` 기준)
- [`axis-memory.md`](axis-memory.md): 하네스 **메모리 축** 설계. 메모리 관련 연구에서 코어 / 플러그인 후보를 도출 (다른 축은 synthesis.md)
- `harnesses/YYYY-MM-DD_<name>.md`: 하네스별 정리 ([`_template.md`](harnesses/_template.md) 사용)
  - 날짜는 **arXiv v1 제출일**(논문이 없으면 공개일). 파일명만으로 시간순 정렬된다.
  - 일(day)을 모르면 `00`으로 둔다 (예: `2026-07-00_<name>.md`). 그 달의 맨 앞에 정렬된다.
- `candidate-notes/YYYY-MM-DD_<name>.md`: 본문까지 정리했지만 candidate로 격하된 시스템의 노트 (같은 형식)

## 관련 서베이 (차별화 대상)

- **Towards Agentic Robots: Model, Data, Environment, and Harness** (arXiv:2610.20442, 2026-10-14).
  기능별 분류(17개 카테고리, 그중 Harness 6개)를 사용하며 시간순 정리나 통제 실험은 없다.
  우리 서베이는 **시간순 + long-horizon 중심 + 아키텍처 단위 비교**로 차별화한다.
