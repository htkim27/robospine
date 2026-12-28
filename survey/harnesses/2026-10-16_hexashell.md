# HexaShell

| 항목 | 내용 |
|---|---|
| 제목 | HexaShell: A Universal Harness for Robot Coding Agents in Simulation and the Real World |
| 저자 / 기관 | Hongcheng Gao, Jianshu Zeng 외 14명 (리드: Hongcheng Gao, Xiao He) / hexafuture.ai |
| 날짜 | v1: 2026-10-16, v2: 2026-10-20, v3: 2026-11-03, **v4: 2026-12-17** (v3 전체 + v4 §4–5와 부록 B.1–B.2, D, I.4, K 일부 읽음) |
| 링크 | arXiv: [2610.23479](https://arxiv.org/abs/2610.23479) / 코드: [HexaFuture/HexaShell](https://github.com/HexaFuture/HexaShell) (Apache-2.0). 이전 버전 HexaShell-Preview(= TaskTools)는 `v1.0` 브랜치 |
| Tier | **core** |
| 제어 모델 / 런타임 | **GPT-6 Astra**, RoboDojo / RoboCasa는 xhigh (max_tokens 32,000), LIBERO-PRO / RoboTwin / RoboDojo Open은 high (8,192). 자체 하네스: 호스트의 에이전트 루프 + 샌드박스 Python 워커. 실물은 v3 기준 GPT-6.1 Terra가 코드 작성, Astra가 판정. **v4는 Claude Opus 5.5가 코드 작성** (PiPER-X는 Astra, FR3는 사람이 판정). v4 헤드라인은 GPT-6.3 Astra (RoboDojo), GPT-6.2 Astra (RoboCasa365, RoboColiseum) |
| 평가 프로토콜 | 스킬 없음은 **제로샷**, 스킬 있음은 **연습 기반** (분석 에이전트가 이전 실행 기록으로 초안, 사람이 검토). RoboDojo 공개 테스트 레이아웃(seed 0–2, 태스크당 30), 공식 리더보드 프로토콜 아님 |
| 축 | exec, percep, memory, safety, cost |
| v4 변경 | **헤드라인 교체**: RoboDojo 스킬 결과(85.00, +234 / −37, Long 54.58 → 82.92)가 v4에서 빠졌다. v4는 태스크별 입력을 금지하는 에이전트 트랙 규칙에 맞춰 스킬 없이 보고한다. 스킬 근거는 RoboCasa365 / LIBERO-Pro2.0 / RoboTwin으로 옮겨졌다. **인지 ablation이 새로 생겼다** (D2). 아래 본문에서 v4라고 적지 않은 수치는 v3 값이다 |
| 검증 상태 | **full*** (v3 HTML 약 180k / 195k자 원문, 부록 A–H. v4는 위 날짜 행의 범위만 원문 확인. **부록 I.1–I.3, J, K 나머지, L(HexaRUA 학습)은 미확인**. 코드: `deploy.yml`, `runtime/episode.py`, `conversation.py`, `llm.py`, `kernel/sandbox.py`, `prompts/robodojo/01_rules.md`, `skills/README.md`) |

## TL;DR

- **베팅**: "모델에게는 **`python`과 `finish` 두 도구만** 주고, 로봇은 샌드박스된 영속 Python 세션 안의 14개 함수로 다룬다. 기하는 SAM 3와 NumPy가 계산한다." 태스크 지식은 코드가 아니라 **한 쪽짜리 Markdown 스킬**로 준다.
- **입증된 것**: 같은 Astra에서 공식 하네스 SR 22.5 → HexaShell **69.9** (스킬 없음, C: 프로토콜 다름). 스킬을 붙이면 85.0 (v3에만 있는 결과), 짝 비교 +234 / −37 (p < 0.001, A). 스킬이 추론 토큰을 44% 줄인다.
- **v4에서 추가로 입증된 것**: 픽셀을 3D 위치로 바꾸는 기하 / 카메라 호출을 빼면 SR 67.8 → 41.8 (420 에피소드, p < 0.001, A). SAM 3만 빼면 62.8 (p = 0.029). 에이전트 트랙 34개 태스크에서 스킬 없이 Astra 74.0, GPT-6.3 Astra 93.2
- **입증 안 된 것**: 이미지 창과 재측정의 이득. 이미지 창 크기를 늘려도 차이가 없다 (p = 0.40).

## 1. 하네스 카드

| 축 | 선택 | 한 줄 |
|---|---|---|
| 제어 구조 | 단일 에이전트 | 응답 하나에 여러 `python` 셀 가능, 순서대로 실행 |
| 행동 인터페이스 | **코드 (SDK)** | `goto(arm, xyz, pitch, yaw, roll, grip, path)`, `gripper`, `home`, `wait` |
| 실행 단위 | **코드 셀** | 정체나 파지 손실 시 셀의 나머지 중단. 응답 100회 / 90분 |
| 인지 / 기하 | **측정 도구 + 코드 계산** | `find`(SAM 3), `measure`(visual hull, 오차 `.err_mm`), `to_world`, `to_pixel`. "VLM은 거리를 직접 추정하지 않는다" |
| 진행 검증 | 모션 결과 객체 | `Move(.reached, .blocked, .dropped, .lag_mm)`, `Grip(.holding, .width_m)`. 성공은 매 행동 후 자동 확인 |
| 메모리 / 컨텍스트 | 텍스트 전체 + 이미지 창 + **연습 기반 메모리 (스킬)** | 이미지 20장 / 10 MB 초과 시 14장으로 (시작 사진 3장 고정) |
| 동시성 | 순차 | 모델이 생각하는 동안 시뮬레이션 정지 |
| 복구 | 모델 재결정 | 도구 호출 없는 응답에 재촉 3회 |
| 안전 | **샌드박스** + dry-run | Landlock, seccomp, import 허용 목록. 실물은 URAI가 모든 모션 계획과 충돌 검사 |
| 하위 정책 | 없음 | |
| 연습 / 적응 | 스킬 있음은 태스크별 연습 | 205개 스킬, 사람 검토 |

## 2. 핵심 설계 결정

증거 등급: **A** = 같은 모델에서 한 요소만 바꾼 비교 / **B** = 같은 모델이지만 여러 요소가 함께 바뀌었거나 표본이 매우 적음 / **C** = 모델이나 다른 조건이 함께 달라 분리 불가 / **D** = 비교 실험 없음. RoboDojo 1,260 에피소드 (Open 제외 짝 비교는 1,020).

### D1. 모델 도구는 두 개, 로봇은 영속 Python 세션의 함수로

- **문제**: 도구를 많이 나열하면 프롬프트가 커지고, 결정 한 번에 한 동작밖에 못 한다.
- **설계**: `python(code)`와 `finish(status, summary)`만. 세션에 `robot`, `np`, `math`가 살아 있고, 14개 함수(모션 4, 인지 5, 상태 5)를 코드로 조합한다.
- **증거**: 같은 Astra, RoboDojo SR: 공식 팀 에이전트 22.48 → **HexaShell 69.92** (Table 3). 공식은 숨긴 레이아웃 50회, HexaShell은 공개 레이아웃 30회라 프로토콜이 다르다 (C). 태스크 전용 명령 327개(약 78,000줄)를 쓴 이전 버전 TaskTools는 46.85 (같은 420 에피소드에서 157 vs 284, B)
- **판정**: 부분 입증. "범용 도구 + 코드 셀"이 "태스크 전용 코드"를 이긴다. 코드 셀은 패턴 3의 행동 밀도 대응

### D2. 기하는 SAM 3와 NumPy가, 오차와 함께 계산한다

- **설계**: `measure`가 SAM 3 마스크 윤곽으로 visual hull을 만들어 중심, 윗면, 크기, 파지 각도, 오차 추정(`.err_mm`)을 돌려준다. 두 시점 차이가 약 5 mm를 넘으면 경고. 한 시점만 있으면 높이는 측정하지 않는다.
- **증거** (v4 §4.6, Table 5. Astra high, 스킬 없음, seed 2의 420 에피소드, **A**)

  | 구성 | SR | Precision | Long | 성공 수 | p |
  |---|---|---|---|---|---|
  | 전체 | 67.8 | 48.8 | 48.8 | 278 | – |
  | SAM 3 제거 | 62.8 | 35.0 | 47.5 | 257 | 0.029 |
  | 기하 / 카메라 제거 | 41.8 | 10.0 | 25.0 | 169 | < 0.001 |
  | 이미지만 | 40.2 | 7.5 | 31.3 | 165 | < 0.001 |

  기하가 없으면 SAM 3의 유무는 차이가 없다 (p = 0.74). v3에는 ablation이 없었다. 로봇 호출 비율: goto 41–43%, look 19–21%, measure 10–11%, to_world 8–10%
- **판정**: **입증됨 (v4).** 꼭 필요한 것은 분할이 아니라 **픽셀 → 3D 변환**이다. SAM 3는 변환이 있을 때만 값을 한다 (주로 Precision).

### D3. 태스크 지식은 사람이 검토한 한 쪽짜리 Markdown 스킬로

- **문제**: 일반 도구만으로는 정밀 태스크와 긴 태스크에서 반복 실수를 한다.
- **설계**: 섹션 5개 (판정 기준 / 흐름 / 검증된 파라미터 / 흔한 실패와 해결 / 전형적 스텝 비용). 분석 에이전트가 이전 실행의 셀, 출력, 이미지를 읽고 근거를 표시해 초안을 쓰고 **사람이 모든 초안을 검토**한다. 205개 중 코드가 든 것은 3개
- **증거**: 1,020 짝 에피소드 667 → 864 (**+234 / −37, p < 0.001**, A). SR 69.92 → 85.00, Precision 52.50 → 86.25, **Long 54.58 → 82.92**. 추론 토큰 **−44%**, 턴 −17%, 스텝 −19%. RoboCasa +466 / −72, LIBERO-PRO 54개 태스크 252 → 531
- **증거 (v4)**: 위 RoboDojo 비교는 v4에 없다. RoboCasa365 1,500회 59.3 → 85.6 (+466 / −72. 스킬 없는 쪽만 이미지 창 50장), LIBERO-Pro2.0 3,390회 75.6 → 90.8 (+573 / −55, 이득 중 322건이 한 태스크), RoboTwin 750회 84.9 → 96.8 (+101 / −12), 모두 p < 0.001. 이득은 일반 도구로 못 풀던 태스크에 몰린다 (14개 태스크가 순이득 394 중 253)
- **판정**: **입증됨.** 연습 기반 플러그인 (M5). 사람 검토가 들어간다는 점을 함께 보고해야 한다.

### D4. 생성 코드는 샌드박스에서 돈다

- **설계**: Landlock으로 파일 접근 제한(읽기 전용 Python + 작업 공간), ABI ≥ 4면 TCP 차단, seccomp(x86_64)로 fork / exec / kill / ptrace 차단, import 허용 목록 약 40개. 셀당 CPU 120초, 유휴 150초, 총 1,800초. `dry_run=True`로 움직이지 않고 도달 가능성과 스텝 비용 확인
- **증거**: 비교 없음 (D)
- **판정**: 미입증. Code Mode 하네스의 가장 구체적인 안전 경계 설계

### D5. 이미지는 창으로 관리하고 시작 사진은 고정한다

- **설계**: 사진 20장 또는 10 MB를 넘으면 가장 오래된 비고정 사진부터 자리표시자로 바꿔 14장으로 줄인다. 텍스트는 전부 유지 (도구 출력 16,000자 초과 시 앞 10,000 + 뒤 6,000)
- **증거**: 창 20 / 14 → 90 / 60 (스킬 없음): 805 → 818 (+109 / −96, **p = 0.40**, A)
- **판정**: 창을 키워도 효과 없음. 작은 이미지 창으로 충분하다.

### D6. reasoning effort는 xhigh

- **증거**: high → xhigh, 스킬 없음 615 → 667 (+120 / −68, p < 0.001). 스킬 있음 782 → 844 (p < 0.001). xhigh는 턴당 추론 토큰이 2.4–3.3배 (App D, A)
- **판정**: **입증됨.** JustRUA(Codex medium이 최고)와 결과가 다르다. 런타임과 하네스가 다르면 최적 effort도 다르다.

## 3. 한눈에 보는 흐름

```mermaid
flowchart TB
    CARD["태스크 카드<br/>지시문 · 스텝 예산 · 시작 자세<br/>시작 사진 3장 (고정) · 점수표 · 스킬"]
    SYS["시스템 프롬프트 6부<br/>규칙 · 로봇 · API · 보기 · 행동 · 확인 (약 35k자)"]

    subgraph HOST["호스트: 에이전트 루프"]
        LLM{"GPT-6 Astra<br/>python / finish"}
        WIN["이미지 창<br/>20장 / 10 MB 초과 → 14장"]
        LLM --> WIN --> LLM
    end

    subgraph SB["샌드박스 워커 (Landlock · seccomp · import 허용 목록)"]
        PY["영속 Python 세션<br/>robot · np · math"]
        MOT["goto · gripper · home · wait<br/>dry_run · contact · gentle"]
        PER["look · find (SAM 3) · measure<br/>to_world · to_pixel"]
        ST["task · state() · things · image · camera"]
        PY --> MOT
        PY --> PER
        PY --> ST
    end

    STOP{"정체 / 파지 손실?"}
    SIM["RoboDojo (생각하는 동안 정지)"]
    END(["성공 · 스텝 한도 · finish · 응답 100 / 90분"])

    CARD --> LLM
    SYS --> LLM
    LLM -- "python(code)" --> PY
    MOT --> SIM --> STOP
    STOP -- "예: 셀 나머지 중단" --> LLM
    STOP -- "아니오" --> PY
    PY -- "출력 · 오류 · 상태줄" --> LLM
    LLM -- "finish(status, summary)" --> END
    SIM --> END
```

## 4. 벤치마크 성과

**v4 (2026-12-17)**. RoboDojo 에이전트 트랙은 Open을 뺀 34개 태스크이고 벤치마크가 제공하는 설명 외의 태스크별 입력을 금지한다.

| 설정 | 모델 | 벤치마크 | SR / 점수 |
|---|---|---|---|
| RoboDojo 팀 에이전트 | GPT-6 Astra | 에이전트 트랙 34개 | 20.4 |
| HexaShell-TaskTools (태스크 전용 코드, 공식 평가) | GPT-6 Astra | 같음 | 44.8 / 52.0 |
| **HexaShell 스킬 없음** | GPT-6 Astra | 같음, 공개 레이아웃 1,020회 | **74.0 / 79.0** (Prec 67.1, Long 64.2) |
| 같음 | GPT-6.2 Astra | 같음 | 84.8 / 87.6 |
| 같음 (하네스 후속 버전) | GPT-6.3 Astra | 같음 | **93.2 / 94.6** |
| 스킬 없음 (스테레오 깊이) | GPT-6.2 Astra | RoboCasa365 1,000회 | 79.2 |
| 스킬 있음 | GPT-6.2 Astra | RoboColiseum Season II (주최 측 실행) | 점수 54.1 (같은 모델 기준 에이전트 27.4) |
| 스킬 없음 | Opus 5.5 | 실물 PiPER-X + Franka FR3 | 117/140 (76/90 + 41/50) |

- 비용 (Table 24, Astra, 에이전트 트랙): 33.2턴, 프롬프트 1,029k 토큰(캐시 92%), 출력 11.1k, 에피소드당 평균 1,414초
- 태스크 전용 코드는 개발에 쓴 420 에피소드에서도 다시 돌리면 152건(36%)만 성공한다. 같은 420 테스트에서 157 vs 284

**v3 (2026-11-03)**

| 설정 | 벤치마크 / 프로토콜 | 수치 | 출처 |
|---|---|---|---|
| 공식 팀 에이전트 (같은 Astra) | RoboDojo 공식 | SR 22.48 / 점수 28.97 | Table 3 |
| **HexaShell 스킬 없음** | RoboDojo 공개 레이아웃, 1,260 | **SR 69.92 / 75.73** (Gen 64.44, Prec 52.50, LH 54.58, Mem 98.89, Open 79.17) | Table 3 |
| **HexaShell 스킬 있음** | 같음 | **SR 85.00 / 88.81** (Prec 86.25, **LH 82.92**) | Table 3, 6 |
| HexaShell-TaskTools (공식 평가) | RoboDojo 공식 | 46.85 / 53.18 | Table 3 |
| RoboCasa365 | 1,500 | 59.3 → 85.6 (스킬) | Table 4 |
| LIBERO-PRO | 1,560 | 96.7 (스킬, 스킬 없음 78.3은 시드 다름) | Table 8 |
| RoboTwin 2.0 | 750 | 96.8 (스킬, 스킬 없음 82.2는 조건 다름) | Table 9 |
| 실물 양팔 PiPER-X | 9개 × 10 | 76/90 | Table 5 |

- long-horizon 태스크별 (스킬 없음 → 있음): make kong 0 → 30, fasten screws 10 → 30, plug in charger 9 → 28, pack into box 8 → 26, build tower 14 → 29 (§3.4)
- 실패: 스킬 있을 때 1,020건 중 153건에서 쥔 물체 미끄러짐, 그중 46%만 성공 (나머지 91%) (§3.5)
- 비교 가능성: 공개 레이아웃 자체 실행이라 공식 리더보드와 직접 비교하지 않는다. 공식 평가는 제출했지만 결과 없음

## 5. 우리 하네스로 가져갈 것

| 후보 | 구분 | 근거 | 다음 행동 |
|---|---|---|---|
| 코드 셀 실행 단위 (도구 2개 + 영속 세션) | **코어** 후보 (exec) | C / B (D1) | 공백 2: 짧은 상한 × 가드 체인 × 코드 셀 비교 |
| 샌드박스 경계 (파일 / 네트워크 / 프로세스 / import) | **코어** (safety) | D (D4) | 안전 축 조사 |
| `dry_run` 미리 보기 | 플러그인 | D | VIA, RAX와 같은 계열 |
| 측정값에 오차 추정을 붙임 (`.err_mm`) | 코어 (percep) | D | |
| 정체 / 파지 손실 시 셀 중단 | 코어 (exec, verify) | D | Reins 첫 실패 정지와 같은 원칙 |
| 사람이 검토한 Markdown 스킬 | **플러그인** (M5) | A (D3) | 사람 검토 비용 보고 |
| 작은 이미지 창 (20 → 14, 시작 사진 고정) | 코어 (memory) | A (D5) | |

## 6. 주의

1. RoboColiseum과 TaskTools를 뺀 수치는 공개 테스트 레이아웃 자체 실행이다. 공식 리더보드(숨긴 레이아웃, 태스크당 50회)와 다르다. 레포 README는 공식 평가 점수 89.80 / SR 87.52를 적었지만(2026-11-30, 규칙 밖 항목까지 섞은 순위) 논문에는 없다.
2. 스킬은 이전 실행 기록에서 만들고 사람이 검토했다. RoboDojo 스킬은 개발 레이아웃에서 4번 개정, RoboTwin 스킬은 표본 안에서 수정됐다.
3. 같은 설정을 다시 돌리면 에피소드의 15–19%가 바뀐다. 수백 에피소드 합계로는 작은 효과를 가릴 수 없다 (저자).
4. 논문 ↔ 코드: 이미지 상한 8 MB vs 10,000,000 바이트. 논문은 Landlock이 "모든 TCP를 막는다"고 하지만 코드는 ABI ≥ 4가 필요하고 seccomp는 x86_64 전용, AF_UNIX 소켓은 허용
5. 부록 I.1–I.3, J, L과 K 나머지 미확인
6. v4의 GPT-6.3 Astra 결과는 모델과 하네스 버전이 함께 바뀌었다. 하네스 효과는 Astra 행끼리만 비교한다.

---

# 부록: 상세 명세

## A. 로봇 함수 14개 (App F, Table 17–18)

| 분류 | 함수 | 인자 / 반환 |
|---|---|---|
| 모션 (스텝 소모) | `goto(arm, xyz, pitch, yaw, roll, grip, path='auto')` | m, 도. pitch 0 = 수평, 90 = 수직 아래. `by=(dx,dy,dz)` 상대 이동. `dry_run=True`, `contact=True`, `gentle=True`. → `Move(.ok, .reached, .blocked, .lag_mm, .dropped, .at, .angles, .steps)` |
| | `gripper(arm, opening)` | 0–1 (1 = 패드 사이 8.9 cm) → `Grip(.holding, .width_m)` |
| | `home(arm='both')`, `wait(n ≤ 200)` | |
| 인지 (스텝 없음) | `look(cams, grid, marks, masks, crop, zoom, tile)` | |
| | `find(cam, words / at / points / box)` | SAM 3 → `Masks` |
| | `measure(target)` | → `Thing(.center, .top, .size, .grip_yaw, .on, .views, .err_mm)` |
| | `to_world(cam, (x,y), z= / pair=)`, `to_pixel(xyz, cam)` | 픽셀은 (열, 행) |
| 상태 (스텝 없음) | `task`, `state()`, `things`, `image(cam)` (480×640×3), `camera(cam)` | |

- Blocked = 정체 또는 목표보다 25 mm 이상 못 미침. Dropped = 쥔 물체가 빠짐

## B. 에피소드 설정 (`deploy.yml`, `episode.py`)

- 응답 100회, 에이전트 시간 5,400초 (게이트웨이 실패 시간 환불), 재촉 3회
- 턴당 사진 최대 8장, JPEG 품질 90
- 각 결과 끝에 "— step X of Y · reply N of 100"
- 규칙 (`01_rules.md`): 에피소드는 태스크가 완료되는 순간 자동 종료. `finish`는 즉시 종료. 에피소드 중 도구 호출 없는 응답 금지
- `finish` status: no_budget, stuck, keep_partial

## C. 스킬 형식 (§2.4, E.6)

- RoboDojo는 "최종 확인"과 (Generalization 12개) "Clutter" 섹션 추가. 중앙값 39–61줄, 2.4–4.3k자
- 근거 표시: "(7 eps)", "R0 8/8", 근거 없으면 "untested"
- 분포: robodojo 34, robocasa 50, libero 71, robotwin 50

## D. 미확인

- 부록 I.1–I.3, J, L, K 나머지, `prompts/robodojo/02–06`, 로봇 / 모션 / 비전 코드, 스킬 검사 스크립트
