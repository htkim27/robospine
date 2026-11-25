# EmbodiedEvo

| 항목 | 내용 |
|---|---|
| 제목 | EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence |
| 저자 / 기관 | Wenyi Li (리드), Yizhe Chi 외 9명 (교신: Kaisen Yang, Qinhuai Na) / Navers Lab, Einsia.AI, Tsinghua |
| 날짜 | v1: 2026-10-13, v2: 2026-10-14 |
| 링크 | arXiv: [2610.18867](https://arxiv.org/abs/2610.18867) / 프로젝트: [lab.einsia.ai/embodiedevo](https://lab.einsia.ai/embodiedevo) / 코드: [Einsia/EmbodiedEvo](https://github.com/Einsia/EmbodiedEvo) (라이선스 미정) |
| Tier | **core** |
| 제어 모델 / 런타임 | **GPT-6 Astra** xhigh (기본), medium. 비교: GPT-5.6 Sol / Luna xhigh. **Codex CLI 0.159.2**, Docker 격리, 네트워크 필터링, CPU 4 / 8 GB |
| 평가 프로토콜 | **연습 기반**: 태스크마다 Playground 장면 1개(테스트 레이아웃과 다름)에서 연습, 스킬과 교훈을 고정해 테스트. dev 5장면 / 태스크(210 에피소드), 전체 50장면 / 태스크(2,100) |
| 축 | memory, exec, cost |
| 검증 상태 | **full** (HTML 본문과 부록 A–F 원문. 코드: README, `task.toml`, `PROTOCOL.md`. `primitives.md`는 404) |

## TL;DR

- **베팅**: "연습 장면에서 코딩 에이전트가 직접 **스킬(파라미터화된 Python)과 교훈(Markdown)**을 쓰고, 테스트 때는 그것만 읽기 전용으로 가져간다." 원본 기록은 넘기지 않는다.
- **입증된 것**: 같은 Astra에서 경험 없음 → 자기 진화 dev SR **8.50 → 30.17** (A, 연습 효과). Astra가 쓴 스킬이 약한 모델도 올린다 (Sol 3.17 → 12.03). 원본 기록 대비 성능은 같고 비용은 53% 적다.
- **입증 안 된 것**: 스킬과 교훈 각각의 효과 (저자: "do not isolate one artifact's causal effect"). Precision(13.25)과 Long-horizon(23.50)은 여전히 낮다.

## 1. 하네스 카드

| 축 | 선택 | 한 줄 |
|---|---|---|
| 제어 구조 | 단일 에이전트 (코딩 에이전트) | Codex, 에피소드마다 새 에이전트와 작업 공간 |
| 행동 인터페이스 | **코드 (SDK)** | `step(action)`에 관절 또는 EEF 목표 + 그리퍼. IK와 보간은 네이티브 제어기 |
| 실행 단위 | 코드 셀 | 제출한 Python이 여러 `step`을 호출. 에피소드당 실행 100회 |
| 인지 / 기하 | 이미지만 (+ 에이전트가 직접 엶) | 헤드와 손목 카메라. 깊이나 별도 인지 도구 없음 |
| 진행 검증 | 완료 신호 | `step`이 완료 신호와 종료 상태 반환 |
| 메모리 / 컨텍스트 | **연습 기반 메모리 (스킬 + 교훈)** | `skills/`, `lessons/`만 고정해서 테스트에 읽기 전용으로 |
| 동시성 | 순차 | |
| 복구 | 교훈에 기록된 복구 전략 | 예: "bound each translation and inspect the load after each carry stage" |
| 안전 | 최소 (컨테이너 격리) | 논의 없음 |
| 하위 정책 | 없음 | |
| 연습 / 적응 | **태스크별 연습** | Playground 장면 1개, 실행 100회 |

## 2. 핵심 설계 결정

증거 등급: **A** = 같은 모델에서 한 요소만 바꾼 비교 / **B** = 같은 모델이지만 여러 요소가 함께 바뀌었거나 표본이 매우 적음 / **C** = 모델이나 다른 조건이 함께 달라 분리 불가 / **D** = 비교 실험 없음. dev는 조건당 210 에피소드.

### D1. 연습 중에 스킬과 교훈을 바로바로 쓴다

- **문제**: 매 에피소드를 처음부터 다시 풀면 같은 실패를 반복한다.
- **설계**: 프롬프트 "Whenever an observation reveals a reusable controller pattern, a repeated failure, a recovery strategy, or an important edge case, pause and write it to skills/ or lessons/ immediately". 스킬은 "open-loop step 호출을 이름만 바꾼 것"이면 안 되고 파라미터, 전제 조건, 한계, 근거를 적는다.
- **증거**: dev, Astra xhigh: 경험 없음 14.77 / 8.50 → 자기 진화 **38.64 / 30.17** (점수 / SR). wiki 포함 기준 20.67 / 13.36 → 42.42 / 35.08 (Table 4, A)
- **판정**: 연습 효과는 **입증됨.** 제로샷과 분리해서 인용한다.

### D2. 원본 기록 대신 정제한 스킬과 교훈만 넘긴다

- **문제**: 연습 기록을 그대로 넘기면 비싸다.
- **설계**: 고정 시 `skills/`, `lessons/`만 넘기고 실행한 프로그램, 임시 파일, 관측은 버린다.
- **증거**: 원본 기록 36.41 / 29.78 vs 스킬·교훈 38.64 / 30.17. 차이 +2.23 [−2.60, 7.25] (유의하지 않음). 에피소드당 비용 **$12.20 → $5.73 (−53%)**, 캐시 읽기 82.6% → 97.6% (Table 8, A)
- **판정**: 성능은 같고 **비용 절감은 입증됨.**

### D3. 강한 모델이 쓴 스킬을 약한 모델이 읽는다

- **증거**: Astra xhigh 하네스를 쓴 SR: Astra medium 4.33 → 23.06, Sol 3.17 → 12.03, Luna 0.00 → 5.50. 약한 모델이 스스로 진화하면 Sol 2.50, Luna 0.00 (Table 6, A)
- **판정**: **입증됨.** AMP1(Opus 메모리로 Qwen 19.3 → 45.4)과 같은 방향

### D4. 다른 태스크의 경험도 도움이 된다

- **증거**: 12개 목표 태스크: 경험 없음 7.35 / 1.67, 같은 태스크 31.78 / 23.06, 관련 태스크 21.53 / 16.39, **무관한 태스크 26.00 / 18.33** (Table 11, B)
- **판정**: 부분 입증. "태스크 이름이 비슷하다고 전이가 잘 되는 것은 아니다" (§4.4)

## 3. 한눈에 보는 흐름

```mermaid
flowchart TB
    subgraph PG["Playground (연습, 장면 1개, 실행 100회)"]
        A1["Codex + Astra xhigh"]
        EX["step(code)<br/>관절 / EEF 목표 + 그리퍼"]
        FB["피드백: 코드, 카메라, stdout/stderr<br/>완료 신호, 남은 예산"]
        WR["즉시 기록<br/>skills/*.py + .md · lessons/*.md"]
        A1 --> EX --> FB --> A1
        FB --> WR
    end

    FZ[("고정: skills/ + lessons/ (읽기 전용)<br/>프로그램 · 관측 · 기록은 버림")]

    subgraph TS["Test (장면마다 새 에이전트)"]
        A2["Codex (Astra / 약한 모델)"]
        RD["스킬 인덱스와 파일 읽기<br/>헬퍼 소스를 코드 앞에 붙임"]
        EX2["step(code) × ≤100"]
        A2 --> RD --> EX2 --> A2
    end

    WR --> FZ --> RD
```

## 4. 벤치마크 성과

| 설정 | 모델 | 벤치마크 / 프로토콜 | 점수 / SR | 출처 |
|---|---|---|---|---|
| **EmbodiedEvo (wiki 포함)** | Astra xhigh | RoboDojo 전체 2,100, 연습 후 | **44.48 / 37.82** (Gen 34.12/29.67, Prec 23.65/13.25, **LH 37.20/23.50**, Mem 71.90/69.67, Open 55.52/53.00) | Table 3 |
| 공식 Astra (RoboProbe) | Astra | 같음, 제로샷 | 28.97 / 22.48 | Table 3 |
| VPP2 / PhysicalRSI | 학습 정책 | 리더보드 | 39.26 / 32.26, 36.27 / 31.38 | Table 3 |
| dev 경험 없음 → 자기 진화 | Astra xhigh | 210 | 14.77 / 8.50 → 38.64 / 30.17 | Table 4 |
| 비용 | 경험 없음 / 원본 기록 / 스킬·교훈 | 에피소드당 | $4.06 / $12.20 / $5.73 | Table 8 |

- dev 기준선(Astra 8.50 SR)이 공식 Astra(22.48)와 크게 다르다. 프로토콜이 달라 같은 기준선이 아니다.
- 비교 가능성: 연습 기반. RoboDojo 현황표의 제로샷 행과 섞지 않는다.

## 5. 우리 하네스로 가져갈 것

| 후보 | 구분 | 근거 | 다음 행동 |
|---|---|---|---|
| 연습 중 스킬(코드) + 교훈(문서) 즉시 기록, 테스트에는 읽기 전용 | **플러그인** (memory M3–M5) | A (D1) | 연습 예산 보고 |
| 원본 기록 대신 정제본만 전달 (비용 −53%) | 플러그인 설계 원칙 | A (D2) | |
| 강한 모델이 쓴 메모리를 약한 모델에 | 플러그인 | A (D3) | AMP1과 함께 패턴 7 |
| 실행 횟수 예산 (에피소드당 100) | 코어 (예산) | D | |

## 6. 주의

1. 연습 기반이다. Playground는 테스트 레이아웃과 다르지만 같은 태스크다.
2. `task.toml`의 테스트 장면 수(25)와 논문(50)이 다르다.
3. dev 세트는 비용 때문에 골랐다. SR은 범주 균형 평균이다.
4. 무관한 태스크 경험이 관련 태스크보다 높게 나온 것은 표본(12개 태스크) 탓일 수 있다.

---

# 부록: 상세 명세

## A. 인터페이스 (Table 1)

| 함수 | 동작 |
|---|---|
| `get_instruction()` | 태스크와 목표 |
| `get_observation()` | 이미지와 로봇 상태, 물리를 진행시키지 않음 |
| `step(action)` | 관측, 완료 신호, 종료 상태 반환 |
| `reset()` | Playground 전용, 네이티브 행동 예산만 갱신 |

- 제출: `python scripts/env.py exec submission/solution.py [--include ...]`
- 예산: 실행 100회 / 체인 또는 테스트 에피소드, 네이티브 행동 예산은 태스크별 (예: 400, 1,100, 300)

## B. 스킬과 교훈 형식 (App A)

- 스킬: Python + 짝 Markdown (예: `ee_motion.py/.md`, `pick_place.py/.md`). 파라미터화, 전제 조건, 한계, 근거
- 교훈: 실패 패턴, 진단 신호, 복구 전략, 예외 상황, 미해결 질문
- 크기 제한 없음. 전이 패키지 예: 146개 파일, 388,507 바이트
- 테스트 프롬프트: "a result from Playground may not transfer to this scene."

## C. 미확인

- `primitives.md` (404), 개별 스킬 코드
