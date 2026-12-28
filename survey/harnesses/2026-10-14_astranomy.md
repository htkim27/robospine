# Astranomy

| 항목 | 내용 |
|---|---|
| 제목 | Astranomy: An empirical study of GPT-6 Astra as a native robot policy |
| 저자 / 기관 | Jenai Xuning Yang, Ashna Khetan, Shun Zhang / NVIDIA |
| 날짜 | 프로젝트 페이지 2026-10-14 (CoRL 2026 LBR). arXiv "coming soon" (2026-11-24, 2026-12-28 제목 검색 0건) |
| 링크 | 프로젝트: [research.nvidia.com/labs/srl/projects/astranomy](https://research.nvidia.com/labs/srl/projects/astranomy/) / 코드: [NVlabs/RoboLab `policies/ai_native`](https://github.com/NVlabs/RoboLab/tree/main/policies/ai_native) |
| Tier | **core** |
| 제어 모델 / 런타임 | **GPT-6 Astra** (기본 medium, 호출당 완성 토큰 8,192). Direct는 API 직접 호출, Agentic / Orchestrated는 Codex 세션. Orchestrated의 하위 정책 Cosmos3-Nano-Policy (DROID로 미세조정된 WAM) |
| 평가 프로토콜 | **제로샷**. RoboLab-120 (DROID 로봇, 집어 놓기 120개 태스크 × 5회, seed 0–4). ablation은 30개 부분 집합(조건당 150), 컨텍스트 연구는 23개. 추론 중 시뮬레이션 정지 |
| 축 | action, exec, memory, subpolicy, cost |
| 검증 상태 | **full*** (논문 미공개. 프로젝트 페이지 본문을 원문으로 읽음, 마지막 약 8,000자(비용 표, 한계 §7)는 페이지 자체가 잘림. 코드: `DESIGN.md`, README. 논문 미공개) |

## TL;DR

- **베팅**: 하나의 하네스가 아니라 **Astra를 정책으로 쓰는 세 방식**(Direct / Agentic / Orchestrated)과 행동 공간, 컨텍스트, 프롬프트 기하를 체계적으로 비교한다.
- **입증된 것**: 절대 EEF가 관절, B-스플라인보다 낫다 (72.7 vs 48.7 vs 37.3, A). **프롬프트에 카메라와 그리퍼 기하를 넣으면 Direct 19.3 → 72.7** (A). 추론이 실행 시간의 **97%**다. 영속 세션(Agentic)은 +8.5p지만 비용이 18배다 ($36.40 vs $1.96).
- **입증 안 된 것**: Agentic의 도구(+2p, 이득 불분명), 계획 단계, 모션 피드백 효과는 잡음 수준이다. 비용 표와 한계 섹션은 읽지 못했다.

## 1. 하네스 카드 (세 방식)

| 축 | Direct | Agentic | Orchestrated |
|---|---|---|---|
| 제어 구조 | 단일 에이전트 (상태 없음) | 단일 에이전트 (영속 Codex 세션) | **계층 (정책 호출)** |
| 행동 인터페이스 | **원시 EEF (절대)** 청크 3–15개 | 원시 EEF (절대) 1개 | 정책 제안 수락 / 수정 / EEF 목표 |
| 실행 단위 | 청크 (전부 실행) | 목표 1개를 1–5 제어 스텝 | 15스텝 정책 제안 검토 |
| 인지 / 기하 | **기하 주입 (프롬프트에 카메라 + 그리퍼)** | 같음 + 선택 도구 (crop, calculate) | 같음 |
| 진행 검증 | 없음 (RoboLab만 종료 판정) | 같음 | 같음 |
| 메모리 / 컨텍스트 | 호출 간 기억 없음, 프레임 t−14 / t−7 / t | **전체 기록** + 노트, `memory_*` 도구 | 제한된 메모리 |
| 동시성 | 순차 | 순차 | 순차 |
| 복구 | 출력 오류 시 수리 요청 2회 → 안전 정지 | 모델 재결정 | Astra가 개입 (14.5% 스텝) |
| 안전 | **호스트 검증** (목표가 현재 자세에서 0.05 m / 0.35 rad 이내), IK 클리핑 | 같음 | 같음 |
| 하위 정책 | 없음 | 없음 | **WAM을 도구로** (Cosmos3-Nano-Policy) |
| 연습 / 적응 | 제로샷 | 제로샷 | 제로샷 |

## 2. 핵심 설계 결정

증거 등급: **A** = 같은 모델에서 한 요소만 바꾼 비교 / **B** = 같은 모델이지만 여러 요소가 함께 바뀌었거나 표본이 매우 적음 / **C** = 모델이나 다른 조건이 함께 달라 분리 불가 / **D** = 비교 실험 없음. 30개 태스크 × 5 = 조건당 150.

### D1. 행동 공간은 절대 EEF

- **문제**: 모델이 어떤 행동 표현을 가장 잘 다루는가?
- **설계**: EEF `[x, y, z, qw, qx, qy, qz, gripper]` (Robotiq base_link, DROID 루트 좌표계) vs 관절 vs B-스플라인 (제어점 6개), 각각 절대 / 상대 / 델타
- **증거** (Direct, Fig. 6, A): EEF 절대 **72.7** · 델타 66.0 · 상대 64.7 · 관절 절대 48.7 · 델타 43.3 · B-스플라인 37.3. 120개 전체: EEF 66.3 / 관절 50.2 / B-스플라인 38.8. Agentic에서는 EEF 86.0 vs 관절 84.0으로 차이가 작다.
- **판정**: **입증됨** (Direct에서). 패턴 4의 근거

### D2. 프롬프트에 카메라와 그리퍼 기하를 넣는다

- **문제**: 모델이 이미지에서 로봇 좌표를 추정하지 못한다.
- **설계**: 카메라 파라미터와 그리퍼 형상을 프롬프트 텍스트로 제공
- **증거** (Fig. 10, A): Direct 기본 **19.3** → +그리퍼 35.3 → +카메라 62.7 → **+둘 다 72.7**. Agentic 83.3 → 86.0 (영속 세션은 스스로 보정)
- **판정**: **입증됨.** 상태 없는 호출일수록 기하 주입이 결정적이다 (패턴 5).

### D3. 컨텍스트는 텍스트 전체 + 최근 이미지

- **설계**: Agentic 컨텍스트 정책 비교 (23개 태스크, 캐시 없이 돌리기 비싸서)
- **증거** (Table A4, B: 표본 작음): 전체 기록 23/23 · **텍스트 전체 + 최근 이미지 22/23** · 텍스트 기록 20/23 · 최근 텍스트 + 최근 이미지 17/23 · 이미지 기록 13/23. Direct 관측 기록: 현재만 49.3 vs t−14 / t−7 / t 72.7
- **판정**: 부분 입증. 텍스트를 지우는 것이 이미지를 지우는 것보다 해롭다 (axis-memory 발견).

### D4. 영속 세션(Agentic) vs 상태 없는 호출(Direct)

- **증거** (RoboLab-120, Fig. 2): Direct 66.3%, 18.56초 / 호출, 에피소드당 160k 토큰 / **$1.96** vs Agentic **74.8%**, 13.37초, 30.9M 토큰 / **$36.40** (B: 행동 단위와 컨텍스트가 함께 다름)
- **판정**: +8.5p에 비용 18배. 비용은 1급 지표다 (패턴 8).

### D5. 청크를 길게 하면 호출은 줄지만 성공도 준다

- **증거** (23개 공유 성공 태스크, Fig. 7, A): 청크 3–15 72.7%, 45.8회 호출 vs 16–32 66.7%, 17.5회 (**호출 −62%, −6p**)
- **판정**: **입증됨.** 결정 예산과 정확도의 교환 (패턴 3)

### D6. 정책 제안을 검토하고 필요할 때만 개입한다 (Orchestrated)

- **증거**: 66.5% (Cosmos3 단독 36.8%), $17.72. Astra가 전체 스텝의 14.5%를 넘겨받음. 개입 사유: 파지 실패 64.4%, 잘못된 목표 20.2% (Fig. 22, C)
- **판정**: 비용 절반에 Agentic보다 낮다. 하위 정책 플러그인 참고

## 3. 한눈에 보는 흐름

```mermaid
flowchart TB
    OBS["관측<br/>왼 / 오 어깨 + 손목 RGB (384×216)<br/>관절 · 그리퍼 · EEF 상태"]
    GEO["프롬프트: 카메라 파라미터 + 그리퍼 형상"]

    subgraph DIR["Direct (상태 없음)"]
        D1["Astra API<br/>프레임 t−14, t−7, t"]
        CH["EEF 청크 3–15개"]
        D1 --> CH
    end

    subgraph AGT["Agentic (영속 Codex 세션)"]
        A1["Astra + 전체 기록<br/>NOTES.md · 선택 도구"]
        ET["execute_eef_target<br/>목표 1개 × 1–5 스텝"]
        A1 --> ET
    end

    subgraph ORC["Orchestrated"]
        WAM["Cosmos3-Nano-Policy<br/>15스텝 제안"]
        REV{"Astra 검토<br/>수락 / 수정 / EEF 목표"}
        WAM --> REV
    end

    VAL{"호스트 검증<br/>목표 ≤ 0.05 m · 0.35 rad<br/>스텝당 IK 클리핑"}
    SIM["RoboLab (15 Hz)<br/>추론 중 정지 · 종료는 RoboLab만"]

    OBS --> D1
    OBS --> A1
    OBS --> REV
    GEO --> D1
    GEO --> A1
    CH --> VAL
    ET --> VAL
    REV --> VAL
    VAL -- "통과" --> SIM --> OBS
    VAL -- "출력 오류: 수리 요청 2회 → 안전 정지" --> SIM
```

## 4. 벤치마크 성과 (RoboLab-120, Fig. 2)

| 방식 | SR / 점수 | 호출당 지연 | 에피소드당 비용 |
|---|---|---|---|
| Direct (EEF) | 66.3 / 76.7 | 18.56초 (추론 97.0%) | 160k 토큰 / $1.96 |
| **Agentic** | **74.8 / 83.6** | 13.37초 (97.8%) | 30.9M 토큰 / $36.40 |
| Orchestrated | 66.5 / 79.1 | 11.50 / 2.74초 (94.9%) | 11.0M 토큰 / $17.72 |
| Cosmos3-Nano-Policy 단독 | 36.8 / 51.9 | 0.71초 | – |
| π0.5 | 28.0 / 43.4 | 0.05초 | – |

- 모델 비교 (Direct, 30개): Astra 72.7, Sol 33.3, Claude Opus 5.5 25.3, Luna 2.0
- reasoning medium 72.7% / 17.06초 / $2.26 vs xhigh 74.5% / 44.91초 / $4.93
- 비교 가능성: RoboLab-120이라 RoboDojo와 비교 불가. AMP1이 같은 벤치마크에서 Opus 5.5로 82.8%

## 5. 우리 하네스로 가져갈 것

| 후보 | 구분 | 근거 | 다음 행동 |
|---|---|---|---|
| 절대 EEF 행동 | **코어** | A (D1) | JustRUA와 함께 패턴 4 |
| 카메라 + 그리퍼 기하를 프롬프트에 | **코어** | A (D2) | |
| 텍스트 전체 + 최근 이미지 | **코어** (memory M1) | B (D3) | |
| 호스트 검증 (현재 자세 근처만 허용) + IK 클리핑 + 출력 오류 시 안전 정지 | **코어** (safety) | D | 안전 축 조사 |
| 종료는 환경만 판정 (모델 done 없음) | 실험 프로토콜 | D | |
| 정책 제안 검토 / 개입 (Orchestrated) | 플러그인 (subpolicy) | C (D6) | EBench 정책 도구와 비교 |

## 6. 주의

1. 논문이 아직 없다. 프로젝트 페이지 끝부분(비용 표, 한계)은 잘려서 읽지 못했다. 검증 상태 full*
2. 태스크당 5회. "per-task variability를 특징짓기에 부족하다" (저자)
3. Fig. 2는 비용을 "성공 에피소드당", 요약은 "에피소드당"이라고 해서 기준이 불분명하다.
4. Direct 청크 수 표기가 그림(1–15)과 본문(3–15)에서 다르다.

---

# 부록: 상세 명세

## A. Direct (DESIGN.md)

- 입력: 지시문, RGB 3대(기본 `--history-length 15 --history-stride 7` → t−14, t−7, t), 관절 / 그리퍼 / EEF 상태 전체. 이전 응답은 유지하지 않음
- 출력 전체를 검증한 뒤 시뮬레이션 진행. 오류 시 같은 관측으로 수리 요청 2회, 모두 실패하면 "one measured-state safe hold" 후 재계획. 부분 디코딩된 출력은 실행하지 않음
- 행 단위 한도: 0.02 m, 0.1 rad

## B. Agentic

- `execute_eef_target`: "one COMPLETE absolute target and 1 to 5 control steps at 15 Hz"
- 작업 공간: `observations/`, `scratch/`, `NOTES.md`. 선택 도구(셸, 계산, 이미지 확인)는 기본 꺼짐. 켜면 에피소드당 19.7회 사용, 86.0 → 88.0
- IK: 스텝마다 damped least-squares, 위치 오차 0.02 m, 회전 0.1 rad, 관절 증분 0.05 rad로 제한. "Actual movement may be smaller."
- 안내: "A gripper command or valid IK result is not proof of grasp or task success."

## C. 그 외 ablation

- 계획: 명시 86.0 / 없음 90.0 / 금지 81.0
- 모션 피드백: 있음 85.9 / 없음 85.2
- 확장 인터페이스 vs 원래: 86.0 vs 80.0 (McNemar p = 0.108)
- 지시 모호화: Direct 72.7 → 64.0, Agentic 86.0 → 85.3

## D. 미확인

- arXiv 논문 전체 (§4.2–7), 비용 표, 한계 섹션
