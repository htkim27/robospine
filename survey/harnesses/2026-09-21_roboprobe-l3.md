# RoboProbe L3 Inspect EEF (GPT-6 Astra 공식 RoboDojo 엔트리)

| 항목 | 내용 |
|---|---|
| 제목 | An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond (하네스 코드: RoboProbe) |
| 저자 / 기관 | Wenbo Zhang, Kaixuan Wang, Yutao Ouyang 외 9명 (Tianxing Chen 등). 기관은 미기재 / GitHub org "RoboProbe" |
| 날짜 | v1: 2026-09-21, v3: 2026-12-10 (v1 ↔ v3 HTML 비교: **수치 변화 없음**. 비교 대상이 2026-09-10 리더보드 스냅샷임을 명시하고, 시연 / 교란 / 실물 결론의 표현을 더 조심스럽게 바꿈) |
| 링크 | arXiv: [2609.24170](https://arxiv.org/abs/2609.24170) / 코드: [RoboProbe/RoboProbe](https://github.com/RoboProbe/RoboProbe) (`policy/RoboDojo_Agent_L3_Inspect_EEF`, Apache-2.0, 최종 라이선스 TBD) / 공식 결과: `results/l3_inspect_eef_official_2100` |
| Tier | **core** |
| 제어 모델 / 런타임 | **GPT-6 Astra** (`gpt-6-astra`), reasoning effort medium. OpenAI Responses API를 직접 호출하고 function calling을 쓴다 (`parallel_tool_calls: false`). 같은 하네스로 GPT-5.5, DeepSeek-Flash도 평가 |
| 평가 프로토콜 | **제로샷**: 태스크별 연습 없음. RoboDojo 공식 42개 태스크 × 50 에피소드 = 2,100. 태스크 레시피(공식 위키의 설명과 채점 기준)를 프롬프트에 넣는다 |
| 축 | action, exec, percep, memory, safety |
| 검증 상태 | **full*** (논문 HTML은 앞부분 약 80k자를 원문으로, 나머지는 요약으로 읽음. 코드: `policy.py`, `docs.py`, `pose.py`, `model.py`, 공식 결과 README를 원문으로 읽음. cuRobo 설정, RoboDojo 리포트 페이지 본문은 미확인) |

## TL;DR

- **베팅**: "하네스는 **최소한**으로. 모델은 RGB만 보고 월드 좌표의 절대 EEF 목표를 직접 정하고, 하네스는 그 목표까지 계획해서 끝까지 재생만 한다." 프리미티브, 깊이, 좌표 조회는 일부러 주지 않는다.
- **입증된 것**: 이 최소 하네스로도 Astra가 RoboDojo 공식 리더보드 1위(SR **22.48%**, 점수 28.97)를 했다. 같은 하네스에서 GPT-5.5는 0.88%다. 즉 이 결과는 **모델 능력의 기준선**이다. 시연을 넣으면 오히려 떨어진다 (22.9 → 17.9 / 12.9, A등급).
- **입증 안 된 것**: 하네스 요소 각각의 효과. 이 하네스의 한계는 후속 연구(JustRUA, HexaShell, uni)가 요소를 하나씩 바꿔 가며 드러냈다. 실물에서는 **위험한 행동으로 평가가 중단**됐다.

## 1. 하네스 카드

| 축 | 선택 | 한 줄 |
|---|---|---|
| 제어 구조 | 단일 에이전트 | Responses API 대화 1개, 턴당 도구 호출 1개 |
| 행동 인터페이스 | **원시 EEF (절대, 월드 좌표)** | `move_eef`: 팔당 7차원(x, y, z, pitch, roll, yaw, gripper), 양팔 14차원. 지정 안 한 차원은 현재 값 유지 |
| 실행 단위 | 단일 호출, **계획 전체 재생** | cuRobo 계획을 끝까지 재생. 모션당 최대 10초(250스텝) |
| 인지 / 기하 | **이미지만** | RGB 3대. 깊이, 물체 자세, 좌표 조회 없음. "Cartesian targets must be estimated from RGB" |
| 진행 검증 | 도착 오차 보고 | 다음 관측에 "이전 목표에서 20 mm, 0.0° 떨어짐" 같은 도착 확인. 완료 판정 도구 없음 |
| 메모리 / 컨텍스트 | 텍스트 전체 + 이미지 최근 2턴 | 오래된 이미지는 "[earlier camera image omitted to save context]"로 대체 (논문. 코드 기본값은 전부 유지 → 부록 F) |
| 동시성 | 순차 | |
| 복구 | 모델 재결정 | 계획 실패나 범위 위반은 "움직이지 않았다"고 돌려줌. 별도 루틴 없음 |
| 안전 | 최소 (좌표 범위 검사) | 차원별 범위 밖 목표는 거부. 충돌 검사나 힘 한도는 없음. "충돌 없는 안전한 실행을 보장하지 않는다" |
| 하위 정책 | 없음 (L3) | 행동 경로에 사전 학습 정책 없음 |
| 연습 / 적응 | 제로샷 | 태스크 레시피만 제공 |

## 2. 핵심 설계 결정

각 결정을 **문제 → 설계 → 증거 → 판정** 순서로 쓴다. 증거 등급: **A** = 같은 모델에서 한 요소만 바꾼 비교 / **B** = 같은 모델이지만 여러 요소가 함께 바뀌었거나 표본이 매우 적음 / **C** = 모델이나 다른 조건이 함께 달라 분리 불가 / **D** = 비교 실험 없음

### D1. 프리미티브 없이 절대 EEF 목표 하나만

- **문제**: 프런티어 모델이 "정책으로서" 얼마나 하는지 재려면 하네스가 대신 해 주는 것이 없어야 한다.
- **설계**: 도구는 `move_eef`(14차원 절대 grasp-point 목표 + `note`)와 `give_up` 두 개뿐이다. pick / place / pregrasp 같은 프리미티브는 없다. 각도는 "곧게 아래를 향한 자세" 기준이다.
- **증거**: 같은 하네스에서 Astra 22.48% vs GPT-5.5 0.88% vs DeepSeek-Flash 1.92% (모델 효과, 하네스 효과 아님). 하네스 요소에 대한 비교는 이 논문 안에 없다 (D). 후속 연구 JustRUA는 이 하네스를 출발점으로 상대 좌표(33.9)와 시맨틱 연산(34.6)이 절대 좌표(38.0)보다 나쁘다는 것을 보였다 (JustRUA 안에서 A).
- **판정**: 기준선으로서 의미가 크다. "절대 EEF가 기본값"이라는 결론은 이 하네스가 아니라 JustRUA가 입증했다.

### D2. 하네스가 계획하고 끝까지 재생

- **문제**: 모델이 관절 궤적을 직접 낼 수는 없다.
- **설계**: grasp-point 목표를 flange 자세로 바꾸고(도구 축 방향 0.1501 m), 팔마다 cuRobo로 계획한 뒤 끝까지 재생한다. 모션당 최대 10초(25 Hz × 250스텝)이고, 넘으면 "더 작은 모션으로 나누라"며 거부한다. 그리퍼는 팔이 도착한 뒤에 움직인다.
- **증거**: 이 논문 안에는 없다 (D). JustRUA에서 재생을 **20스텝으로 자르자** 34.7 → 38.0, Precision 9.4 → 25.0 (A). 긴 재생이 정밀 태스크에서 손해라는 뜻이다.
- **판정**: "계획 전체 재생"은 기준선의 약점으로 확인됐다. 짧게 움직이고 다시 보는 쪽이 낫다.

### D3. RGB만 주고 좌표는 모델이 추정

- **문제**: 리더보드의 에이전트 엔트리는 시뮬레이터 깊이를 쓸 수 없다. 모델이 이미지에서 직접 공간을 읽어야 한다.
- **설계**: 시스템 프롬프트에 "깊이나 월드 좌표 조회는 없다"고 명시한다. 도착 오차만 다음 관측에서 알려 준다.
- **증거**
  - 카메라 교란 (레이아웃 8개, B: 표본 매우 적음): 기본 8/8, 헤드 카메라 제거 6/8, 오른쪽 손목만 3/8, 모션마다 흔들림 3/8, 축 부호 반전 4/8
  - 후속 연구들: 깊이와 좌표 계산을 넣으면 크게 오른다 (JustRUA 헛손질 파지 41 → 15, uni 카메라 파라미터 31.3 → 55.0)
- **판정**: 기준선의 가장 큰 약점이다. 패턴 5("기하는 LLM 바깥에서")의 출발점이 된다.

### D4. 시연은 넣지 않는다

- **문제**: 문맥 내 시연이 도움이 되는가?
- **설계**: 기본은 제로샷, 레시피만 준다.
- **증거**: 340쌍 비교에서 제로샷 **22.9%** vs 이미지 시연 17.9% vs 텍스트 시연 12.9% (A)
- **판정**: 시연은 손해다. JustRUA(시각 시연 39.9 vs 38.0, 표준편차 안쪽)와 같은 방향이다.

### D5. 예산과 포기

- **문제**: 무한 루프와 비용 폭주를 막아야 한다.
- **설계**: LLM 호출 170회(논문 본문은 100회로 적음) + 벤치마크 자체 스텝 한도. 모델이 `give_up(reason, hindsight)`로 스스로 끝낼 수 있다.
- **증거** (공식 2,100 에피소드 기록)
  - 종료 원인: give_up 928, 스텝 한도 975, 호출 예산 소진 63, 기록 누락 134
  - **give_up으로 끝난 928건 중 성공 0건.** 스텝 한도로 끝난 975건 중 47.0% 성공
  - 에피소드당 API 호출 60.4회, 토큰 1.42M (출력 7,882, 추론 4,143), **캐시 적중 9.0%**, 성공 1회당 API 호출 252회
- **판정**: 거의 절반이 give_up으로 끝난다. 포기가 너무 이르다는 뜻일 수도, 포기 판단이 정확하다는 뜻일 수도 있다(포기 후 계속했을 때의 결과는 없다). 캐시 적중 9%는 이미지 압축이 캐시를 깨기 때문으로 보인다. Reins의 일괄 압축 설계(캐시 88–91%)와 대비된다.

### D6. 실물 안전은 모델 판단에 맡기지 않는다 (교훈)

- **문제**: 같은 하네스를 실물에 그대로 쓰면 어떻게 되는가
- **설계**: 좌표 범위 검사 외에 안전 계층이 없다.
- **증거**: 실물 평가는 모델이 "물리적으로 불합리하거나 안전하지 않은 행동을 반복"해서 **중단**됐고, 일부 사고로 장비가 손상됐다 (부상 없음). 진단용 33회 시행에서 점수 6.97, SR 3.03% (선택된 표본, 공식 아님) (§5, App. I)
- **판정**: 저자 결론은 "모델 판단에만 의존하지 말고 독립된 안전 검사와 정지 장치가 필요하다"다. **안전 축에서 가장 직접적인 실패 사례**다.

## 3. 한눈에 보는 흐름

```mermaid
flowchart TB
    SYS["system prompt<br/>로봇 설명 · 두 예산 · Embodiment notes<br/>'Cartesian targets must be estimated from RGB'"]
    GOAL["Goal: 지시문<br/>+ TASK RECIPE (설명, 채점 기준)"]

    subgraph LLM["GPT-6 Astra · Responses API · medium"]
        CTX["대화 기록<br/>텍스트 전부 · 이미지 최근 2턴"]
        CALL{"도구 호출 1개"}
        CTX --> CALL
    end

    subgraph HAR["하네스 (비학습)"]
        VAL{"범위 검사<br/>예: left_z ∈ [0.7, 1.565]"}
        TF["grasp-point → flange<br/>(도구 축 0.1501 m)"]
        PLAN{"cuRobo 계획<br/>팔마다"}
        CAP{"≤ 10 s (250 steps)?"}
        PLAY["끝까지 재생<br/>팔 도착 후 그리퍼"]
        VAL -- "통과" --> TF --> PLAN
        PLAN -- "성공" --> CAP
        CAP -- "예" --> PLAY
    end

    SIM["RoboDojo<br/>양팔 ARX X5, 25 Hz"]
    OBS["관측<br/>RGB 3대 (헤드, 양 손목)<br/>14차원 grasp-point 상태 · 관절 12개 (읽기 전용)<br/>도착 오차 · 남은 스텝"]
    END(["종료: give_up · 스텝 한도 · 호출 170회"])

    SYS --> CTX
    GOAL --> CTX
    CALL -- "move_eef(targets, note)" --> VAL
    CALL -- "give_up(reason, hindsight)" --> END
    VAL -- "범위 밖: 움직이지 않음" --> OBS
    PLAN -- "실패: 'Neither arm moved'" --> OBS
    CAP -- "아니오: 나눠서 하라" --> OBS
    PLAY --> SIM --> OBS
    OBS --> CTX
```

## 4. 벤치마크 성과

| 모델 | 벤치마크 | SR / 점수 | Gen | Prec | **Long** | Mem | Open | 출처 |
|---|---|---|---|---|---|---|---|---|
| **GPT-6 Astra** | RoboDojo 공식 2,100 에피소드 | **22.48% / 28.97** | 33.36 | 12.65 | **21.45** | 43.04 | 34.36 | Table 1, 결과 README |
| GPT-5.5 | 같음 | 0.88% / 1.13 | 0.19 | 0.42 | 0.51 | 1.67 | 2.87 | Table 1 |
| DeepSeek-Flash | 태스크당 10회 (420) | 1.92% / 2.99 | 2.42 | 1.75 | 2.12 | 2.17 | 6.50 | Table 1 |

- Astra는 공개 정책 40개를 포함한 43개 엔트리 중 1위다.
- 차원별 점수는 Precision(12.65)이 가장 낮고 Long-horizon(21.45)이 그다음이다.
- 비용 (Astra, 공식 실행): 전체 API 호출 118,767회, 토큰 2.79B. 지연 시간은 공유 클러스터의 벽시계라 모델끼리 비교할 수 없다.
- 이후 연구들이 이 수치를 "같은 Astra, 공식 하네스" 기준선으로 쓴다: HexaShell SR 69.92 (v4에서는 34개 태스크 기준 20.4 → 74.0), uni 점수 51.90, JustRUA 50.3 (평가 세트).

## 5. 우리 하네스로 가져갈 것

| 후보 | 구분 | 근거 | 다음 행동 |
|---|---|---|---|
| 이 하네스 자체 | **실험 기준선** | 공식 리더보드 | 우리 실험의 L0 대조군으로 그대로 재현 (코드 공개, Apache-2.0) |
| 시연을 기본으로 넣지 않음 | 코어 기본값 | A (D4) | |
| 도착 오차를 다음 관측에 보고 | 코어 | D | JustRUA가 그대로 유지. 비용이 거의 없음 |
| 거부 사유를 구체적으로 반환 ("left_z가 [0.7, 1.565] 밖", "Neither arm moved") | 코어 | D | Reins의 수치 판정 반환, RAX의 한계 이름 반환과 같은 계열 |
| 모션당 최대 재생 시간 상한 | 코어 | JustRUA A | 10초는 너무 길다. 20스텝(0.8초) 쪽이 근거 있음 |
| 안전을 모델 판단에 맡기지 않음 | **코어 원칙** | 실물 사고 사례 (D6) | 안전 축 조사의 출발점 |

## 6. 주의

1. **논문과 코드가 다르다.** LLM 호출 예산은 논문 본문 100회, 코드와 공식 결과 170회다 (공식 실행은 170). 이미지는 논문이 "최근 2턴"이라고 하지만 코드 기본값은 전부 유지다. 공식 실행이 어느 쪽인지 확인하지 못했다.
2. 이전 기록의 "벤치마크 제어 스텝 500회"는 이 레포와 논문에서 찾지 못했다 (JustRUA가 공식 한도를 500으로 적음).
3. 실물 진단 33회는 선택된 표본이라 공식 수치가 아니다.
4. RoboDojo 리포트 페이지(robodojo-benchmark.com)는 본문이 로드되지 않아 확인하지 못했다.

---

# 부록: 상세 명세

## A. 시스템 프롬프트 (코드 `_system_message`)

- 시작: "You are controlling a real robot embodiment named 'robodojo-arx-x5'."
- "Respond with exactly one tool call per turn."
- "Cartesian targets must be estimated from RGB; no depth or world-coordinate query is available."
- 두 예산(LLM 호출, 환경 스텝)이 함께 줄어들고 먼저 바닥나는 쪽이 에피소드를 끝낸다고 알린다.
- Embodiment notes (`docs.py`): 좌표계, 그리퍼 극성(0 닫힘, 1 열림), 시점 활용 조언, 접촉 근처에서는 수 mm 단위로 보정, 채점을 위해 끝날 때 양팔을 0.15 m / 20° 이내로 되돌릴 것

## B. 매 턴 입력

- 텍스트 상태 블록 (`_state_block`)
  - "Instruction: ..."
  - 14줄: `<arm>_x, _y, _z, _pitch_deg, _roll_deg, _yaw_deg, _gripper` (왼팔 먼저. 위치 소수 4자리, 각도 1자리, 그리퍼 2자리)
  - 관절 12줄 (라디안, "not commandable")
  - 도착 확인: "Arrival check for the previous move_eef target: left 20 mm and 0.0 deg away."
  - 남은 환경 스텝
- 이미지: RGB 3대 (헤드, 왼손목, 오른손목). 해상도는 미확인
- 태스크 레시피 예: "The robot needs to understand the language instruction, identify the target object, and pick it up." 채점: "0: ... not lifted high enough" / "100: ... lifted at least 10 cm"

## C. 도구 스키마

| 도구 | 인자 | 규칙 |
|---|---|---|
| `move_eef` | `targets`: {차원 이름: 값}, `note`: "지금 보이는 것과 이 동작을 고른 이유, 한두 문장" (둘 다 필수) | 지정 안 한 차원은 관측값 유지. 겹치지 않는 두 호출은 병합 |
| `give_up` | `reason`, `hindsight` | "Acknowledged give_up." |

**차원 범위** (논문 App. A, 코드): left_x [−1.1, 0.5], right_x [−0.5, 1.1], y [−1.25, 0.35], z [0.7, 1.565], pitch [−180, 180], roll [−90, 90], yaw [−180, 180], gripper [0, 1]. 단위는 m와 도. pitch는 월드 +x, roll은 +y, yaw는 +z 축 회전. 기준 쿼터니언 (0.5, −0.5, 0.5, 0.5) wxyz

**응답 문구**
- 수락: "Accepted: playing <N> waypoints (<s>s)." + 그리퍼 문장 + "The next observation reports how close the grasp point landed."
- 범위 위반: "target for 'left_z' is outside [0.7, 1.565]" (움직이지 않음, 다시 시도 가능)
- 도달 불가: "<arm> arm pose unreachable (planner status: ...). The robot did not move; choose another pose. Neither arm moved."
- 재생 상한 초과: "...over the 10s playout cap; split it into smaller motions"

## D. 모션 실행

- 각도 → 쿼터니언: X(pitch), Y(roll), Z(yaw) 순서로 적용한 뒤 기준 쿼터니언을 곱한다.
- flange = grasp − 0.1501 × 도구 축. 집게 깊이 0.015 m, 테이블 z 0.765, 최소 파지 z 0.70
- 스텝 수: 팔은 관절별 (총 변화량 / 관절 최대 스텝)의 최대값, 그리퍼는 |변화량| / min(선언값, 0.18). 양팔이 같은 스텝 수를 공유한다.
- 재샘플링: 플래너의 첫 점을 건너뛰고 목표에서 끝낸다.
- 정지 시 팔은 마지막 자세, 집게는 마지막 명령값을 유지한다.

## E. API 호출

- Responses API, function tools, `parallel_tool_calls: false`, reasoning effort medium
- 재시도 최대 12회, 백오프 1, 2, 4, 8, 16, 30초 + 지터, 타임아웃 60초. 429 오류 시 키 교체
- 도구 호출이 없거나 JSON이 깨지면 수리 메시지를 최대 3회 보낸다 (요약으로만 확인)
- `imitate_sorting_sequence` 태스크는 첫 호출을 24초(600스텝) 미뤄 시연 동작을 보게 한다. 예산은 쓰지 않는다.

## F. 논문 ↔ 코드 차이

| 항목 | 논문 | 코드 / 공식 결과 |
|---|---|---|
| LLM 호출 예산 | 100 (§3.3, App. A) | 170 (`_default_max_llm_calls`, 결과 README) |
| 이미지 유지 | 최근 2턴 | `KEEP_ALL_IMAGES=True` 기본값 (끄면 최근 2턴) |
| 모션 길이 | 상한 언급 없음 | 10초(250스텝) 상한 |

## G. 분류 체계 (RoboProbe)

- **L3**: "행동 경로에 사전 학습된 로봇 정책이 없다. LLM이 비학습 하네스를 쓰거나 벤치마크 고유 행동을 직접 낸다." (`docs/minimal_harness.md`)
- **L2**: 동결된 사전 학습 정책을 LLM이 보조한다. 순위에는 들어가지만 레퍼런스 구현은 없다.
- L0, L1: 읽은 자료에 정의가 없다.

## H. 미확인 / 다음 확인

- 공식 실행의 이미지 유지 설정 (환경 변수 값)
- 논문 §4 이후 원문 (요약으로만 읽음)
- cuRobo 설정, 이미지 해상도
- RoboDojo 리포트 페이지 본문
