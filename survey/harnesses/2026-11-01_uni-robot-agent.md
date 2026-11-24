# uni-robot-agent

| 항목 | 내용 |
|---|---|
| 제목 | Democratizing Robot-Use Agents: A Unified Harness with Open Models |
| 저자 / 기관 | 28명 / Tsinghua, UC Berkeley |
| 날짜 | v1: 2026-11-01, v2: 2026-11-03 |
| 링크 | arXiv: [2611.01560](https://arxiv.org/abs/2611.01560) / 코드: [Open-RUA/uni-robot-agent](https://github.com/Open-RUA/uni-robot-agent) (MIT, PyPI v0.2.0, 논문 이후 기능 다수 추가) |
| Tier | **core** |
| 제어 모델 / 런타임 | **GPT-6 Astra** (medium), **Qwen3.8-Flash-Next** (오픈, xhigh), DeepSeek-V4.1-Flash, GPT-5.6 / 6.1 Sol 등. 런타임 Codex / Claude Code (+ 실험적 OpenCode 등) |
| 평가 프로토콜 | **제로샷**. RoboDojo 42개 × seed 3 × 레이아웃 2 = 252 에피소드 (공식 2,100 아님). 지시문 2개를 채점 기준 없이 명확화. 실물 ARX 양팔 19개 태스크 |
| 축 | concur, percep, action, cost |
| 검증 상태 | **full*** (HTML §1–6과 표 1 원문, 부록 A–G는 요약만. 코드: README, `docs/architecture.md`, `execution/parallel.py`, `tools/gripper/motion.py` 원문. 프롬프트 원문 미확인) |

## TL;DR

- **베팅**: "하나의 하네스로 **오픈 모델과 프런티어 모델을 모두** 돌린다. 도구는 통합하고, 추론과 실행을 **겹치며**, 모든 관측을 불변 스냅샷에 묶는다."
- **입증된 것**: 같은 모델에서 하네스만 바꾸면 Astra 28.97 → **51.90**, Qwen 1.90 → **31.39** (C: 공식은 다른 프로토콜). **카메라 파라미터가 결정적**: Astra RGB 전용 31.29 → +카메라 55.04, 깊이는 +0.79뿐 (A).
- **입증 안 된 것**: 동시성이 **성공률**에 주는 효과. 시간 단축(4.8–73.7%)은 태스크 5개 × 1회로만 측정했다. 논문이 말하는 "불확실한 완료 차단"은 코드 기본 설정에 없다.

## 1. 하네스 카드

| 축 | 선택 | 한 줄 |
|---|---|---|
| 제어 구조 | 단일 에이전트 | Hybrid 모드는 코드에만 (π0.5, GR00T 등) |
| 행동 인터페이스 | 원시 EEF (절대, 월드 좌표) | `move(targets=[{arm, pose[x,y,z,roll,pitch,yaw], opening}])`, `grasp`, `release`, `hold` |
| 실행 단위 | 짧은 모션 + 명확한 정지 사유 | 도착 / 발산 / 정체 / 위험 모션 / max_steps에서 정지, `stop_reason` 반환 |
| 인지 / 기하 | **기하 주입 + 측정 도구** | RGB + 카메라 파라미터 (깊이는 선택). `locate`는 과거 스냅샷 기준, 삼각측량 도구 |
| 진행 검증 | 모션 결과 상세 + 판정 분리 | 도구 성공 / 에이전트 완료 / 태스크 성공을 따로 보고. `finish`는 접수 확인만 |
| 메모리 / 컨텍스트 | 이미지 일괄 대체 (캐시 보존) | 오래된 이미지를 묶음으로 텍스트 자리표시자로, 예산 초과 시 같은 모델로 압축 |
| 동시성 | **추론-실행 겹침 (2단계)** | 에이전트 ↔ 도구는 백그라운드 작업 핸들, 도구끼리는 자원별 FIFO 큐 |
| 복구 | 재계획 모드 (코드) | 실패 결과를 읽고 새 스냅샷을 받기 전까지 월드 변경 호출 거부 |
| 안전 | 모션 한도 | 스텝당 활성 팔 > 0.2 m / 0.8 rad, 비활성 팔 > 0.05 m / 0.25 rad면 `unsafe_motion` 정지 |
| 하위 정책 | 없음 (논문 기준) | |
| 연습 / 적응 | 제로샷 | 스킬은 읽기만 (효과 작음) |

## 2. 핵심 설계 결정

증거 등급: **A** = 같은 모델에서 한 요소만 바꾼 비교 / **B** = 같은 모델이지만 여러 요소가 함께 바뀌었거나 표본이 매우 적음 / **C** = 모델이나 다른 조건이 함께 달라 분리 불가 / **D** = 비교 실험 없음

### D1. 카메라 파라미터를 준다 (깊이는 선택)

- **문제**: RGB만으로는 3D 좌표를 못 구한다.
- **설계**: 이미지마다 내부 / 외부 파라미터를 붙이고 삼각측량 도구를 준다. 실제 깊이, CAD, 숨은 주석, 판정 피드백은 주지 않는다.
- **증거** (§5.1, A): Astra RGB 전용 **31.29 → +카메라 55.04 → +깊이 55.83** (깊이 +0.79). Qwen 9.13 → 31.39 → 35.89 (깊이 +4.50)
- **판정**: **입증됨.** 강한 모델은 카메라 파라미터만으로 98.6%를 얻는다 (패턴 5).

### D2. 같은 하네스로 모델을 바꾼다

- **증거** (Table 1): Astra RoboProbe 28.97 → uni 51.90 → +깊이 56.76. Qwen RoboProbe 1.90 → RPent 7.75 → GAP 21.01 → uni 31.39 → +깊이 35.89. 공식 하네스 수치는 다른 프로토콜 (C)
- 모델 세대: GPT-5.6 Sol 24.04 → GPT-6.1 Sol 45.63. Qwen3.5–3.7, GLM-5.3 Flash는 SR 0%
- 비용: Qwen **$1.09** / 에피소드 (31.39) vs Astra **$21.29** (51.90)
- **판정**: 하네스가 상한을 정한다는 근거 (패턴 1). 오픈 모델도 이 하네스에서는 학습 정책보다 높다.

### D3. 추론과 실행을 겹친다 (2단계 동시성)

- **문제**: 추론 동안 로봇이 놀고, 실행 동안 모델이 논다.
- **설계**: 1단계, 도구 호출은 작업 핸들을 즉시 반환하고 결과에 의존하는 결정만 기다린다 (`wait_for_tool`, `get_tool_result`, `cancel_tool`, `flush_queue`). 2단계, 같은 자원(팔)의 호출은 제출 순서대로, 다른 자원은 병렬(최대 4). "reading an existing snapshot can overlap movement"
- **증거** (§6.2, 태스크 5개 × 1회, Astra medium, B): 겹침 비율 84.5–93.8% vs 직렬 0%. 에피소드 시간 **4.8–73.7% 단축** (swap_T 34.7 → 12.5분). 성공률 비교 없음
- **판정**: 시간 단축은 부분 입증. 성공률 효과는 우리 실험 공백 5번

### D4. 관측을 불변 스냅샷에 묶는다

- **설계**: 이미지, 보정, 로봇 상태를 스냅샷 ID에 묶고, `locate`는 그 스냅샷에 대한 증거일 뿐 현재 위치를 보장하지 않는다. 스텝 API는 `expected_state_version`을 받아 오래된 상태를 거부한다. 잃어버린 응답은 영수증으로 맞추고 절대 자동 재실행하지 않는다.
- **증거**: 비교 없음 (D)
- **판정**: 미입증이지만 동시성을 쓰려면 필수 안정성 장치다.

### D5. 정지 사유를 세분해서 돌려준다

- **설계**: 도착, 발산 (오차 점수가 0.01 넘게 2번 연속 증가), 정체 (4스텝 창에서 개선 < 0.1 × 허용 오차), 위험 모션, max_steps 등. 결과에 팔별 목표 / 실제 자세, 위치 / 방향 오차, 실행 스텝 수
- **증거**: 비교 없음 (D)
- **판정**: 미입증. K1, HexaShell의 정지 조건과 같은 계열

## 3. 한눈에 보는 흐름

```mermaid
flowchart TB
    LLM{"에이전트 (Codex / Claude Code)<br/>Astra · Qwen · DeepSeek"}

    subgraph L1["1단계: 에이전트 ↔ 도구"]
        BG["백그라운드 호출 → job_id 즉시 반환"]
        WT["wait_for_tool / get_tool_result<br/>(결과 의존 결정만 대기)"]
    end

    subgraph L2["2단계: 도구 간 스케줄러"]
        Q1["팔 자원 큐 (FIFO)"]
        PAR["병렬 (최대 4)<br/>스냅샷 읽기 · locate"]
    end

    subgraph MV["move 실행"]
        STEP["스텝마다 IK<br/>expected_state_version 확인"]
        STOP{"도착 · 발산 · 정체<br/>unsafe_motion · max_steps"}
        STEP --> STOP
        STOP -- "계속" --> STEP
    end

    SNAP[("불변 스냅샷<br/>RGB · 카메라 행렬 · 로봇 상태")]
    RES["결과: stop_reason · 팔별 오차<br/>실행 스텝 · 영수증"]

    LLM --> BG --> Q1 --> STEP
    BG --> PAR
    SNAP --> PAR
    STOP -- "정지" --> RES --> WT --> LLM
    STEP --> SNAP
    LLM -- "flush_queue (미시작 작업 취소)" --> Q1
```

## 4. 벤치마크 성과

| 설정 | 모델 | 벤치마크 | SR / 점수 | 출처 |
|---|---|---|---|---|
| RoboProbe (공식) | Astra | RoboDojo 공식 | 22.48 / 28.97 | Table 1 |
| **uni-robot-agent** | **Astra** | RoboDojo 252 | **46.67 / 51.90** (Gen 37.15, Prec 28.75, **LH 50.31**, Mem 80.56, Open 62.71) | Table 1 |
| + 깊이 | Astra | 같음 | 52.36 / 56.76 | Table 1 |
| **uni-robot-agent** | **Qwen3.8-Flash-Next** | 같음 | **25.00 / 31.39** (LH 23.75) | Table 1 |
| + 깊이 | Qwen | 같음 | 29.58 / 35.89 | Table 1 |
| 학습 정책 | Xiaomi-Robotics-1 / OpenWAM-α / π0.5 | 리더보드 | 13.93 / 20.07, 11.92 / 17.18, 6.93 / 11.44 | Table 1 |
| 실물 ARX 양팔 19개 | Astra / Qwen / π0.5 (10 h 시연 학습) / Dream-1 | 100점 만점 | 80.50 / 53.50 / 47.75 / 43.50 | Table 2 |

- 점수 25 도달까지: 토큰 Astra 7.4M, Qwen 23.5M, DeepSeek 49.9M. 시간 42.6 / 95.5 / 99.2분
- 비교 가능성: 252 에피소드(공식 2,100 아님). "같은 Astra" 현황표에는 이 점을 적어 둔다.

## 5. 우리 하네스로 가져갈 것

| 후보 | 구분 | 근거 | 다음 행동 |
|---|---|---|---|
| 카메라 파라미터 + 삼각측량 도구 | **코어** (percep) | A (D1) | |
| 세분된 정지 사유 + 팔별 오차 반환 | **코어** (exec) | D (D5) | |
| 스냅샷 ID 바인딩, 상태 버전 확인, 영수증 기반 조정 | **코어** (안정성) | D (D4) | |
| 스텝당 이동량 기반 `unsafe_motion` 정지 | 코어 (safety) | D | 안전 축 조사 |
| 2단계 동시성 (작업 핸들 + 자원 큐) | **플러그인** (concur) | B (D3) | 성공률 효과 측정 (공백 5) |
| 이미지 묶음 대체로 캐시 보존 | 코어 (memory) | D | Reins 일괄 압축과 같은 원칙 |
| 도구 성공 / 완료 선언 / 태스크 성공을 분리 보고 | 코어 (verify) | D | |

## 6. 주의

1. 252 에피소드, Astra 깊이 ablation(§5.1)은 seed 1개 × 레이아웃 1개. Table 1(51.90)과 §5.1(55.04)의 Astra 수치가 다르다.
2. 동시성은 태스크 5개 × 1회로만 측정했다 (이전 기록의 "10 에피소드"는 원문과 다름).
3. 논문 ↔ 코드: 논문은 불확실한 완료 시 후속 행동을 막는다고 하지만, 기본 병렬 실행기에는 그 검사가 없고 재계획 모드에서만 강제된다. 코드는 RoboDojo에서 깊이를 기본으로 켠다 (논문 주 결과는 RGB 전용).
4. "학습된 π0.5와 맞먹는다"는 53.50 vs 47.75이고, 실물에서 하네스 쪽만 깊이를 쓴다.
5. 부록 A–G는 요약으로만 읽었다 (effort 설정, 웨이포인트 각도 상한 등).

---

# 부록: 상세 명세

## A. 도구 (`docs/architecture.md`)

| 그룹 | 도구 |
|---|---|
| Gripper | `move`, `grasp` (열림 0.0, 기본 닫힘 예압 유지), `release` (1.0), `hold(steps)` |
| Scene | `view_env_state`, `capture_scene`, `locate` (과거 스냅샷 기준 증거) |
| Skill | `list_skills`, `read_skill`, (`--skill-writing` 시) `write_skill` |
| Episode | `finish` (접수 확인만, 판정 아님) |
| Job (백그라운드 모드) | `wait_for_tool`, `wait_for_tools`, `get_tool_result`, `cancel_tool`, `flush_queue` |

`move` 반환: `targets_reached`, `pose_reached`, `stop_reason`, `stop_evidence`, `steps_executed`, `executed_native_steps`, `no_execution`, `goal_recovery`, 팔별 `target_pose`, `actual_pose`, `position_error_m`, `orientation_error_rad`, `tolerances`

## B. 정지 조건 (`motion.py`)

- 도착: 원래 목표 기준 `pose_reached`
- 발산: e_p + 0.1·e_q가 0.01 넘게 2번 연속 증가
- 정체: 4스텝 창에서 위치와 방향 모두 개선 < 0.1 × 허용 오차
- `unsafe_motion`: 스텝당 활성 팔 > 0.2 m 또는 > 0.8 rad, 비활성 팔 > 0.05 m 또는 > 0.25 rad
- 그 외: `max_steps`, `native_end`, `planning_rejected`, `operator_recovery_required`

## C. 미확인

- 시스템 프롬프트 원문 (`resources/prompts/`), 도구 스키마 파일, 부록 원문
