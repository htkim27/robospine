# 후보 목록

아카이브(`harnesses/`)에 들어가지 않은 항목을 모은다. 아카이브된 하네스 목록은 루트 [README](../README.md#archived-harnesses)에 있다.

## 아카이브 판단 기준

하네스 축 관점에서 판단한다 ([CLAUDE.md](../CLAUDE.md) Focus 참고).

| 결정 | 조건 |
|---|---|
| **아카이브** | (a) 1차 출처 확인 + (b) `core`(프런티어 API 모델이 상위 제어자, 학습 없음)이면서 하네스 축 하나 이상에 **측정된 근거**(같은 모델 비교, ablation, 비용 / 지연 측정)가 있음. 또는 `transfer`라도 **다른 곳에 없는 축 근거**(통제 ablation)를 제공함 |
| **candidate (노트 유지)** | 본문까지 정리했지만 transfer이고, 그 아이디어가 더 강한 근거로 이미 커버되거나 ablation이 없음 / 공정성 문제가 있음 → [`candidate-notes/`](candidate-notes/) |
| **candidate (스크리닝)** | 1차 출처를 훑었지만 위 조건 미달. 사유를 기록 |
| **candidate (미검증)** | 존재만 확인 (`found`) |

## 재구성 이력

- **2026-11-23 격상**: VIA, K1, Astranomy, HexaShell, uni-robot-agent, AMP1
- **2026-11-23 격하**: RoboHarness(Huang), RoboHarness(Qu), 2AM, Matrix with Steps
- **2026-11-24 격상**: RAX (본문 §10.1에서 Claude Opus 5.5 / GPT-6 확인. 같은 모델 RGB-D vs RGB ablation, 병렬 탐색, 에이전트 vs 프로그램 비용 측정)
- **2026-11-24 스크리닝 추가**: HomeBody, Unitree RobotSkills (사용자 제보)
- **2026-11-25 격상 (survey-triage)**: Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook (전체 검토 권장 상위 5건, 본문 full 읽음)
- **2026-11-25 survey-watch**: 전체 검토 권장 11건 신규 (아래 표), 스크리닝 13건, Context 6건, 미검증 10건 추가. PyRUA-Lean은 미검증(리더보드 엔트리)에서 전체 검토 권장으로 이동
- **2026-12-28 survey-watch**: 전체 검토 권장 15건 (새 표), 스크리닝 24건, Context 15건, 미검증 12건 추가. HomeBody는 논문 공개로 전체 검토 권장으로 이동. 2AM은 v3에서 메모리 ablation이 생겨 재검토 대상
- **2026-12-28 추가 (사용자 요청)**: Harness² (전체 검토 권장), Galbot-RUA (스크리닝, 논문 / 코드 공개 대기)
- **2026-12-30 survey-watch + survey-trend** (trend-monitor pool 첫 전체 훑기): 전체 검토 권장 14건 (새 표), 스크리닝 31건, Context 18건, 미검증 9건 추가
- **2026-12-30 survey-trend 2차** (하네스 검색어로 11-25부터 재검색): 전체 검토 권장 15건 (새 표), 스크리닝 28건, Context 20건 추가

## Candidate: 전체 검토 권장 (2026-12-30 추가, `abs+`)

`survey-watch`와 `survey-trend`를 함께 돌려 찾은 14건이다. 초록과 본문의 비교 / ablation 문단만 읽었으므로 수치는 `survey-triage`의 본문 확인 전까지 인용하지 않는다. 우선순위는 이 표 안의 순서다.

| 우선 | 날짜 | 이름 | 출처 | 제어 모델 | 축 | 측정된 근거 / 메모 |
|---|---|---|---|---|---|---|
| 1 | 2026-12-28 | ORA | [2612.45193](https://arxiv.org/abs/2612.45193) | DeepSeek-V4.1-Flash, Qwen 등 오픈 모델 + GPT-6 Astra (비교) | action, percep, cost | **실험 공백 3(두께 × 모델 등급)의 통제 연구**. 태스크 30개 × 2에서 발판을 하나씩 제거: 분할 / 파지 도구는 모델이 코드로 대신하지만 **깊이와 카메라 보정은 대신하지 못한다**. 오픈 모델은 도구 위의 짧은 프로그램이 최선이고, Astra는 어느 인터페이스든 비슷하다. 주 대상이 오픈 모델이라 tier 판단 필요. 우리 소스 10개 인용 |
| 2 | 2026-12-11 | TERN | [2612.18284](https://arxiv.org/abs/2612.18284) | GPT-6 Astra, GPT-6.1 Sol / Terra, GPT-5.6 Sol (Codex CLI) | action, percep, cost | 내비게이션. **모델과 하네스를 고정하고 인터페이스만 단계별로 확장**: 77 → 88%, 도구 호출 −62%, 입력 토큰 −43%. 픽셀 목표는 SR을 올리지만 SPL은 낮춘다. 최소 조건이 MIP와 같으므로 MIP, ATHENA와 함께 검토 |
| 3 | 2026-12-03 | 3DWorld-Nav (World as Interface) | [2612.05553](https://arxiv.org/abs/2612.05553) | GPT-6.1 Sol (주), GPT-6.1 Terra, Kimi 3.1 Pro, Qwen3.8-27B | percep, action | 내비게이션. 재구성한 3D 장면을 가상 시점으로 살피고 찍어서 이동. **같은 모델, 1,000회 인터페이스 ablation**: 2D 지도 추가는 효과 거의 없음, 고정 3D 시점 +2.4p, 자유 시점 +1.6p 추가. 세 모델은 이득, **Qwen3.8-27B는 손해** → 결론 2번(보조 도구는 약한 모델에 이득)과 방향이 반대라 확인 필요 |
| 4 | 2026-12-26 | RUA-RSI | [2612.43061](https://arxiv.org/abs/2612.43061) | Opus 5.5, GPT-6 Astra, Gemini 4 Argon | verify, memory | 첫 프레임으로 만든 시뮬에서 리허설한 뒤 실행. 보류 장면 640개: 한 번 작성 63.3, 실시간 에이전트 67.8, **리허설 79.7**, 이전 태스크로 다듬은 하네스 포함 83.6 (연습 기반). 세 모델 모두 이득. StageCraft / Rehearse, Then Act / RehearseBot보다 표본이 크다 |
| 5 | 2026-12-28 | ActBridge Agent | [2612.44558](https://arxiv.org/abs/2612.44558) | GPT-6.2 Sol | action, eval | **규칙 준수의 비용을 측정**: 스텝 한도 읽기와 레이아웃 튜닝을 빼고 모션 상수를 다시 재자 같은 시드에서 −22.3점. 위원회 평가 43.48 (34개 태스크 × 50회). 실행 간 표준편차 22.9점(태스크-시드당 2회)과 짝 비교 절차는 **우리 실험 설계에 직접 필요**. 손해였던 변경 목록 공개 |
| 6 | 2026-12-25 | Uni-MemRSI | [2612.41662](https://arxiv.org/abs/2612.41662) | GPT-6.2 / 6.3 Astra | memory, percep | 태스크 메모리 유무만 바꾼 짝 비교: 5개 태스크 합산 40 → 66% (20 / 50 → 33 / 50), 시간 −9.6–38.7%. 헤드라인 SR 93.15와 분리해서 읽을 것. 같은 태스크 안의 재사용이고 태스크 간 전이는 평가하지 않음 |
| 7 | 2026-12-27 | Agent2Body | [2612.43096](https://arxiv.org/abs/2612.43096) | GPT-6.3 Astra, GPT-6.1 Terra (Codex), DeepSeek-V4.1-Flash (OpenCode) | action, verify | 휴머노이드 전신 제어를 CLI 명령으로 제공하고, 모션마다 **실제 이동량과 남은 오차를 영수증으로 반환**. 234개 태스크 중 Astra 163, 최고 VLA 129. 처음 보는 태스크에서도 유지 (70.0 / 68.3). 영수증 자체의 ablation은 찾지 못함 |
| 8 | 2026-12-16 | Self-Evolving Harness for RoboMME | [2612.26742](https://arxiv.org/abs/2612.26742) | GPT-6 Astra + 공식 GroundSG VLA | concur, subpolicy, cost | Astra가 VLA에 **실행 예산과 조기 복귀 감시자**를 지정. RoboMME 97.1% (800회). 위임 vs 매 청크 검토 짝 비교(StopCube 10시드): 완료 시간 −44.3%, 입력 토큰 −60.7%, 성공 9 / 10 vs 10 / 10. 헤드라인 비교는 발표 수치와의 비교. embodied-astra-robomme와 같은 벤치마크 |
| 9 | 2026-12-24 | ProDigi | [2612.41434](https://arxiv.org/abs/2612.41434) | GPT-6.3 Astra | percep, action, memory | 손재주 조작 120개 태스크 94.2% (채점 수정 후). ablation: **사전 준비 제거 75.8**, 제공 도구 제거 90.8, 관측 이력을 최신만 남기면 −5p. 준비는 태스크를 보기 전에 하는 코드 작성이라 연습 예산 표기 필요 |
| 10 | 2026-12-22 | TouchICL | [2612.37035](https://arxiv.org/abs/2612.37035) | GPT-6 Astra | percep, concur, exec | 학습 없는 촉각 하네스. 12개 태스크 × 10시드 ablation: 적응형 추론 단위 제거 −8.3p, 스킬 제거 −6.7p. 이상 감지 즉시 정지 68.0 → 74.9. ToaSt, ForceHarness와 함께 접촉 플러그인으로 검토 |
| 11 | 2026-12-28 | Do We Still Need Grasp Detectors? | [2612.44553](https://arxiv.org/abs/2612.44553) | Opus 5.6, Astra 6.3, Gemini 4 Carbon, Qwen4-Max | percep | `abs`. **파지 검출기 유무를 4개 모델에서 비교**: 약한 모델일수록 제안에서 이득을 보고, 점수를 보여 주면 과신해 첫 후보가 틀렸을 때 손해. 결론 2번(두께 × 모델 등급)의 도구 단위 근거 후보 |
| 12 | 2026-12-25 | DexHarness | [2612.42300](https://arxiv.org/abs/2612.42300) | GPT-6.3 Astra, GPT-6.2 Astra | memory | 코딩 에이전트가 공통 도구 → 태스크 스킬 순으로 하네스를 작성 (연습 기반). 같은 Astra로 44.7 → 60.7 → 76.3 (15개 태스크), 이전 버전에도 그대로 이득 (19.7 → 42.3). 벤치마크 훈련 장면 사용 |
| 13 | 2026-12-28 | VLMotion | [2612.44968](https://arxiv.org/abs/2612.44968) | GPT-6.3 Astra (ablation), GPT-6.1 Sol 등 | exec, percep, cost | 같은 에이전트에 끼우는 계획 + 접촉부 확대. 12개 태스크 ablation 58.3 → 68.3, 턴과 토큰도 감소. **손해인 요소도 보고**: 물체 궤적 예측을 덧붙이면 68.3 → 60.0. **원고가 미완성**: 본문에 `[+X.X]` 자리표시자가 남아 있고 RoboDojo 이득이 +2.4p와 +4.3p로 엇갈린다. 새 버전을 기다려 확인 |
| 14 | 2026-12-03 | ManipISA | [2612.05002](https://arxiv.org/abs/2612.05002) | DeepSeek Flash, GPT-6 Astra | action, verify, cost | 명령어 집합처럼 의미가 정해진 행동 계층 + 도달 검사. RoboDojo DeepSeek Flash SR 32.65, 성공당 $0.46. 신뢰성 장치 / 인지 / 실행 제어 ablation 절이 있으나 **수치는 아직 읽지 않음**. Astra 57.14는 다른 하네스와의 비교 |

## Candidate: 전체 검토 권장 (2026-12-30 2차, `abs+`)

`survey-trend`의 검색어를 로봇 하네스로 좁힌 뒤 2026-11-25부터 다시 훑어 찾은 15건이다. 1차 표(바로 위)와 겹치지 않고, 순위는 이 표 안에서만 매겼다. 읽은 범위와 인용 제한은 1차 표와 같다.

| 우선 | 날짜 | 이름 | 출처 | 제어 모델 | 축 | 측정된 근거 / 메모 |
|---|---|---|---|---|---|---|
| 1 | 2026-12-11 | Lento 1.0 (Minimal-Complete ARI) | [2612.18627](https://arxiv.org/abs/2612.18627) | GPT-6 Astra (인터페이스 비교), Qwen3.8-27B FT (본 모델) | action, exec, cost | **인터페이스 풍부도를 단계별로 바꾼 통제 비교** (시드 3개, LIBERO-Pro / RoboTwin / RoboCasa 가중 평균). 제로샷 Astra는 최소 인터페이스 61.3, 제한 없는 코딩 63.5로 거의 같다. 최소 인터페이스에서 피드백 없이 한 번에 출력하면 76.92 → 35.47 (LIBERO 네 스위트 평균). 본 모델은 SFT라 transfer지만 **Astra 부분은 결론 2번(두께)의 직접 근거 후보**. ORA, Robo-Pi와 함께 검토 |
| 2 | 2026-11-26 | STAGE | [2611.35981](https://arxiv.org/abs/2611.35981) | GPT-6 Astra (low) + XR-1 등 VLA + 코드 | subpolicy, exec, memory | 단계 목표를 고정하고 그 안에서 VLA와 코드를 번갈아 실행. RoboCasa365 80회 ablation: 하위 태스크마다 실행기를 고정하면 53.75 → 36.25, 호출 사이의 VLA 문맥을 지우면 → 35.00. **VLA를 플러그인으로 붙일 때의 인계 규칙**에 직접 필요 |
| 3 | 2026-11-29 | EmbodiedBrain | [2611.39655](https://arxiv.org/abs/2611.39655) | GPT-6 Astra (VLN), Qwen3.8-27B / Flash-Next (나머지) | memory, percep, action | 메모리 종류별 제거 실험이 가장 촘촘하다. 진행 기록 제거 81.0 → 73.0 (R2R-CE), 공간 메모리 둘 다 제거 64.6 → 52.8, **텍스트 메모리로 바꿔도 52.8** (ProcTHOR), 조감도 입력 제거 → 48.0. 주의: 태스크마다 모델이 다르다 |
| 4 | 2026-12-11 | One More Look and It'll Explode (iKUN) | [2612.18240](https://arxiv.org/abs/2612.18240) | GPT-6.2 Sol, Claude Opus 5.5, Gemini | verify, safety, recovery | **되돌릴 수 없는 첫 행동의 손실을 정확히 계산**: 도달 가능한 목표 63개 중 16–22개를 첫 행동에서 잃는다. 실행 전 게이트로 첫 행동 손실 57 → 20 / 189, 성공 +13.0p (호출 수 동일). 게이트는 정해진 스텝 수에 맞춰야 하고, 어긋나면 이득이 없다 (3스텝에서 첫 행동 손실 7 / 96, 게이트 없이 5 / 96). 작은 MuJoCo 과제라 일반화는 확인 필요 |
| 5 | 2026-12-15 | ARISE | [2612.24235](https://arxiv.org/abs/2612.24235) | GPT-6.2 Astra (high) + π0.5 | verify, memory, subpolicy | VLA가 낸 궤적을 실행 전에 검사 / 수정. RoboTwin Hard 10개 태스크 × 10시드 ablation: 90.0에서 사전 검사 제거 75.0, 3D 위치 조회 제거 74.0, 스킬 트리 제거 80.0, VLA 제거 78.0. 같은 VLA와 모델로 Harness VLA 84.6, Spotter 71.8 vs 94.2 (전체 태스크). 스킬 트리는 연습 기반 |
| 6 | 2026-11-27 | Predictive Code World (PCW) | [2611.36808](https://arxiv.org/abs/2611.36808) | Qwen3.8-Flash | exec, verify, cost | 정책보다 **태스크의 실행 가능한 세계 모델을 먼저 쓰게** 한다. LIBERO-Pro 80개 태스크 × 50시드, 자기 개선 없이 49.4 → 78.2, 하위 목표 예측까지 83.4. 자기 개선 포함 89.4 (같은 모델의 ASPIRE 63.8). 단일 오픈 모델이라 tier 판단 필요 |
| 7 | 2026-12-28 | MapNavBench | [2612.45578](https://arxiv.org/abs/2612.45578) | Opus 5.5, GPT-6 Astra | percep, eval | 도구 두 개(보기 / 이동)만 고정하고 **지도의 정확도만 바꾼 1,120회**. 축척이 맞는 지도 90% → 스케치 52% (지도 없음 47%). 현재 위치를 매 스텝 알려 주면 스케치도 98% → 부족한 것은 이동이 아니라 위치 파악. 벤치마크지만 인지 도구 설계의 근거 |
| 8 | 2026-12-05 | LoopVLN | [2612.08956](https://arxiv.org/abs/2612.08956) | GPT-6.1 Sol + 학습된 내비게이션 VLA | subpolicy, concur, cost | 한 번 위임할 때의 행동 예산만 4 → 48로 늘리면 SR 63.0 → 78.0, VLM 호출 19.6 → 6.6, 비용 $0.220 → $0.070 (OpenNav-100). 실행 감시 제거 −8.0p. **실험 공백 2(짧은 상한 × 체인)의 내비게이션 근거**. 주의: 조건당 1회, 하위 VLA는 학습됨 |
| 9 | 2026-11-29 | RecurNav | [2611.39306](https://arxiv.org/abs/2611.39306) | GPT-6.1 Sol (주), Qwen3.8-27B (재시도 실험) | memory, verify, cost | **재시도 자체와 교훈의 효과를 분리**: 같은 첫 시도에서 출발해 10라운드 동안 실패 42건 중 교훈 없음 18건, 교훈 있음 27건 회복. MIP Minimal과 비슷한 성공률에 토큰 −37% (RxR-CE). 주의: 같은 경로를 되풀이하는 프로토콜. LEAF와 함께 검토 |
| 10 | 2026-11-30 | PREP (Four Logged Interactions) | [2611.41017](https://arxiv.org/abs/2611.41017) | Claude Opus 5.5 | memory | 기록된 상호작용 4개를 예측 문제로 풀게 한 대화를 그대로 앞에 붙인다. PushObj 350회에서 12.9 → 65.4, 처음 보는 모양 62.7. 도구가 아니라 **문맥 속 경험만의 효과**라는 점이 드물다. 실물은 7 / 20 → 10 / 20으로 작다 |
| 11 | 2026-11-30 | CaAP | [2611.40563](https://arxiv.org/abs/2611.40563) | DeepSeek-V4.1-Flash | memory, verify, cost | 교훈(문장)과 도구(코드) 메모리를 따로 켠 ablation. 한 번 작성: 11.0 → 교훈 35.0 / 도구 31.3 / 둘 다 44.0. **여러 턴에서는 55.0 → 61.3으로 이득이 줄고**, 교훈만 넣으면 51.3으로 이득 없음. 같은 모델, 비슷한 시도 수의 ASPIRE 45.2 vs 73.1 |
| 12 | 2026-11-23 | ReWeave | [2611.31053](https://arxiv.org/abs/2611.31053) | GPT-6.1 Terra (실행), Sol / Sonnet 5.5 (최적화) | memory, exec | 하네스를 자동으로 고치는 최적화. LIBERO-PRO 89.00 → 98.75, RoboDojo 25.50 → 58.25 (연습 기반). **실행 모델과 하네스를 고치는 모델을 따로 바꾼 표**가 있다: 실행을 Terra로 두면 Sol이 고친 하네스 55.0, Sonnet 92.5. 전이 이득(+10p)은 태스크 단위 신뢰구간이 0을 포함 |
| 13 | 2026-11-23 | Agent on Guard (AoG) | [2611.30101](https://arxiv.org/abs/2611.30101) | GPT-6 Astra / GPT-6.1 Sol + Xiaomi-Robotics-1 | concur, subpolicy, recovery | 정책을 지켜보다 개입하고 되돌려주는 시점을 다듬는다. RoboDojo 50.57. 42개 태스크 × 5장면 ablation: 전체 54.17, 개입 개선 제거 38.17, 복귀 개선 제거 36.00. **다듬기 전 하네스는 정책 단독보다 나빴다** (불필요한 개입). 5라운드 연습 기반 |
| 14 | 2026-11-29 | Grounded RSI of Robot Agents | [2611.39595](https://arxiv.org/abs/2611.39595) | DeepSeek-flash (Pi) | memory, safety, eval | 하네스 텍스트만 고치는 자기 개선을 처음 보는 태스크군으로 평가. 보류 99회 중 +18–42회. 이득의 대부분은 **요청 절약**이지 로봇에 대한 지식이 아니다. 검출 가능한 최소 차이(1회 25p, 3회 14p)를 계산해 **우리 표본 크기 결정에 참고**. 요소별 ablation은 1회씩이라 결론 없음 |
| 15 | 2026-12-05 | RoboEden | [2612.08837](https://arxiv.org/abs/2612.08837) | GPT-6.2 Astra | memory, cost | 배치 전에 장면 영상만 보고 스스로 태스크를 만들어 연습. 144회에서 98.6, 같은 시스템의 온라인 전용은 67.4, uni-robot-agent보다 22.9p 높음. 장면별 연습이 필요하므로 연습 예산을 표기해야 한다 |

## Candidate: 전체 검토 권장 (2026-12-28 추가, `abs`–`abs+`)

이번 신규 15건에 Harness² 1건을 더했고, 우선순위는 이 표 안의 순서다 (Harness²는 순위를 매기지 않고 끝에 붙임). 아래 기존 표(ACAP 등 6건)와 별도로 센다. 초록과 본문 일부(ablation 문단)만 읽었으므로 수치는 `survey-triage`의 본문 확인 전까지 인용하지 않는다.

| 우선 | 날짜 | 이름 | 출처 | 제어 모델 | 축 | 측정된 근거 / 메모 |
|---|---|---|---|---|---|---|
| 1 | 2026-12-23 | Robo-Pi (What Makes a Good Harness for Robot-Use Agents?) | [2612.38661](https://arxiv.org/abs/2612.38661) | GPT-6.1 Sol, Gemini 4 Argon, GPT-6 Astra | action, percep, cost, concur | **실험 공백 3(두께 × 모델 등급)에 가장 직접적**. 도구 묶음을 하나씩 제거 (RoboDojo 54개, medium): 공간 도우미 제거 시 Gemini −12개, Sol −4개. 행동 도구 제거 시 Sol 26 → 26, Gemini는 14개로 하락. Codex와 비교하면 EFE 481개에서 33.3 vs 33.9%, 입력 토큰 −48.8%. 주의: 조건당 1회 |
| 2 | 2026-12-22 | LongRua-Mech | [2612.36158](https://arxiv.org/abs/2612.36158) | GPT-6.2 Sol, GPT-6.3 Astra | verify, safety, exec | 결정론적 책임 계층(파지 관리 장부, 접촉 서보, 해제 거부). 같은 모델 ablation: 최소 단계 제어 대비 +30.5p (Sol) / +19.3p (Astra), 필수 라우팅 → 선택 라우팅 +25.8p, **엄격한 승인 → 선택적 승인 +12.6p / +11.3p (과잉 거부의 비용)**. 실험 공백 4, 6. 주의: 자체 실행, 시드 1개 |
| 3 | 2026-12-24 | GroundedRUA | [2612.41331](https://arxiv.org/abs/2612.41331) | GPT-6.2 Sol (동결) | verify, exec, percep | BEHAVIOR-1K 100개 태스크 제로샷 70.7% (300회). 같은 모델, 같은 토큰 ablation: 행동 단위 물리 접지 + 진행 연속성 제거 시 75.0 → 30.0, 연속성만 제거 50.0. **long-horizon 직접 근거**. 주의: ablation은 20개 태스크 1회씩 |
| 4 | 2026-11-25 (v2) | X-Harness (Large-Scale Study of Harness Design) | [2611.34778](https://arxiv.org/abs/2611.34778) | Gemini 3.5 Flash, Sonnet, Opus 5.5, GPT-6 Astra 등 6개 + VLA / WAM 15개 | exec, subpolicy, percep, cost | 47만 롤아웃, 통제 연구 7개. 템플릿은 약한 모델에 이득, 강한 모델에 손해 (패턴 2와 같은 방향). 피드백은 단계별 VLM 호출이 아니라 폐루프 코드에. 주의: 태스크당 5–40 에피소드로 코드를 진화시키고 주로 오프라인 실행 → **core / transfer 판정 필요**. [code](https://github.com/google-research/x-as-policies) |
| 5 | 2026-11-23 | RUIBench | [2611.31115](https://arxiv.org/abs/2611.31115) | Claude Code (Opus 5.5), Codex (Astra) 등 + Qwen3.5-4B FT | action, verify | 인지와 제어를 고정하고 **인터페이스 13종만 교체**: 같은 에이전트 45 → 81%. 실패 에피소드의 다수가 완료를 선언하고, 실패를 알려 줘도 87.5 → 81.2%로만 준다. JustRUA, Show-Harness의 상충을 풀 후보 |
| 6 | 2026-12-17 | HERON-WorldRUA | [2612.29099](https://arxiv.org/abs/2612.29099) | GPT-6 Astra (동결) | verify, percep, exec | 장면 / 몸체 / 쥔 물체를 코드 상태로 유지, 실행 전 0스텝 dry-run, 손목 실루엣 감지와 접촉 반사. RoboDojo 힌트 없이 71.7. 손목 감지 제거가 가장 큰 하락. HexaShell v4가 **규칙 준수 엔트리 중 (자신을 빼고) 최고**로 인용 (82.8). dry-run이 충돌 711건 차단 |
| 7 | 2026-12-22 | HomeBody (논문 공개) | [2612.36163](https://arxiv.org/abs/2612.36163) | Opus 5.5, Astra, Fable 5.2 등 12개 | memory, action, cost | **재검토 조건 충족** (아래 스크리닝 행 참고). 지도 + 장면 메모리 둘 다 있으면 76%, 하나라도 없으면 최대 12% (시뮬 25개 태스크, Opus 5.5). Astra xhigh 진행률 92%, 실행당 $3.95. 주의: ablation의 지도와 메모리는 시뮬레이터에서 초기화. [code](https://github.com/Stanford-TML/homebody) |
| 8 | 2026-12-17 | RAC-Nav | [2612.28726](https://arxiv.org/abs/2612.28726) | GPT-6.2 Astra 등 4개 | **safety**, concur | 초록만 (HTML 없음). 사람 사이 내비게이션. 추론 중 시뮬을 멈추면 SafeSR 17.2, 실시간이면 6.3. **10 Hz 예측 가드 + 비동기 버퍼로 실시간 32.8** (학습 없음, 가드는 LLM 호출 없음). axis-safety 근거 후보 |
| 9 | 2026-12-18 | From Episodic to Continual RUA | [2612.31068](https://arxiv.org/abs/2612.31068) | GPT-6 Astra (조작), GPT-5.6 Terra / GPT-6.1 Sol (내비게이션) | concur, memory, cost | 연속 태스크 8개 × 장면 3개. 같은 모델과 실행기에서 영속 런타임으로 완료 91.7 → 99.2, 응답 −62.3%, 토큰 −77.9%, 이동 −27.5%. 새 세션으로 초기화해도 메모리 백엔드 95.0 (비교 85.0 / 87.5) |
| 10 | 2026-11-26 | LEAF | [2611.36670](https://arxiv.org/abs/2611.36670) | Astra, Opus 5.5, Sonnet 5.5, Sol 등 6개 | memory, verify, eval | 실패 후 재시도 벤치마크. **기록 없는 재시도 vs 기록 유지**: 3회 안 성공 Astra 62 → 86, Opus 5.5 58 → 79. 단일 원인 20%는 기록이 있어야만 성공. 프롬프트만 쓰는 LEAF-Lite 제안 |
| 11 | 2026-12-07 | CARIO | [2612.10357](https://arxiv.org/abs/2612.10357) | GPT-6 Astra (Codex) | exec, action, percep | BEHAVIOR 50회, 같은 모델: Q 0.681 vs RoboHarness 0.520 (손으로 쓴 절차 포함). 같은 도구에서 고정된 작성-실행-디버그 절차로 바꾸면 0.878 → 0.702 (ablation 부분집합) |
| 12 | 2026-12-17 | ATHENA | [2612.27944](https://arxiv.org/abs/2612.27944) | Astra, Opus 5.5 등 | verify, percep, cost | 내비게이션용 최소 하네스 (인지 / 이동 도구 두 종류). R2R-CE 86.0. **정지 검증과 되돌아가기를 넣어도 일관된 이득 없음** → 패턴 6의 반례 후보. 정답 인지를 주면 +13–17p, 이동은 최대 +1.3p. MIP와 함께 검토 |
| 13 | 2026-11-25 | SOLVE | [2611.34750](https://arxiv.org/abs/2611.34750) | GPT-6 Astra, GPT-6.1 Sol | action, exec, cost | 희소한 순서 키포즈. RoboDojo 74.5, RoboLab 84.5, 에피소드당 $1.7. Sol은 노트 없이 61.5, 노트로 68.0. 주의: 헤드라인은 자기 진화 노트 포함 (연습 기반), 공식 하네스와는 전체 시스템 비교 |
| 14 | 2026-12-06 | EVA | [2612.09399](https://arxiv.org/abs/2612.09399) | Opus 5.5 (ablation 모델 확인 필요) | exec, cost | 한 번에 여러 경유점 실행 69 → 82%, VLM 호출 10.2 → 4.2. 실험 공백 2(짧은 상한 × 체인) 관련. Guava와의 비교는 스텝 예산이 달라 혼재 |
| 15 | 2026-12-07 | ToaSt | [2612.10533](https://arxiv.org/abs/2612.10533) | GPT-6 Astra, Fable 5.2 | percep, cost | 원시 촉각 이미지 대신 해석된 촉각 상태: 같은 Astra 73.6 → 85.3, Fable 78.9 → 96.7, 비용 −15% / −31%. ForceHarness와 함께 접촉 플러그인으로 검토 |
| – | 2026-11-30 (v2 12-01) | Harness² | [2611.41846](https://arxiv.org/abs/2611.41846), [project](https://galaxygeneralrobotics.github.io/Harness-2/) | GPT-6 Astra (배포) + Claude Opus 5.5 (도구 제작) | subpolicy, percep, exec, cost | Tsinghua, PKU, Galbot 등. 코딩 에이전트가 시뮬에서 태스크별 도구(VLA 스킬, 키포인트 위치 측정기, 스크립트)를 학습 / 작성하고, 동결한 Astra가 호출. RoboDojo 정밀 태스크 8개 평균 69.0 (태스크별 리더보드 최고의 평균 38.5). **같은 하네스에서 도구 종류를 하나씩 제거** (시드 0, 55개 레이아웃): 위치 측정기 제거 시 plug 96.4 → 20.0, key 95.2 → 3.6, tubes 95.2 → 0.0. VLA 스킬 제거 시 plug 9.1, key 0.0. 스크립트 제거 시 key 0.0, tubes 85.5 (유의차 없음). **학습된 도구라 transfer 후보**: 하위 정책 / 인지 플러그인 근거로 검토. 주의: 태스크별 제작(3–13시간), 시뮬레이터와 CAD 모델 필요, 제작 에이전트가 채점 코드를 읽음 |

## Candidate: 전체 검토 권장 (2026-11-25 이월, `abs`–`abs+`)

core이면서 하네스 축에 측정된 근거가 있어 보이는 항목이다. 상위 5건(Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook)은 2026-11-25 격상해 표에서 뺐다. 아직 스크리닝 수준(초록 + HTML 앞부분, 뒷부분은 도구 요약)이라 수치는 `survey-triage`의 본문 확인 전까지 인용하지 않는다. 우선순위 순.

| 우선 | 날짜 | 이름 | 출처 | 제어 모델 | 축 | 측정된 근거 / 메모 |
|---|---|---|---|---|---|---|
| 6 | 2026-11-23 | ACAP | [2611.31205](https://arxiv.org/abs/2611.31205), [project](https://projects.zxhezexin.com/acap) | GPT-6 Astra | **concur** | 제어 그룹별 비동기 코딩 에이전트, 이벤트 대기, 명령 소유권 이전. 실물 5개 플랫폼, 72회 / 25개 설정: Direct 19.04분 → ACAP 13.67분 (−28%), 반복 90회에서 6개 태스크 모두 단축. **동시성 축의 드문 측정 근거**. 주의: Direct는 멤버 추론 강도가 달라 혼재, 시뮬 없음, 토큰 미보고 |
| 7 | 2026-11-20 | Tripwire | [2611.27182](https://arxiv.org/abs/2611.27182) | GPT-6.1 Sol (+ VLA / WAM 하위 정책, Qwen3.5-9B 트립와이어 VLM) | concur, safety, subpolicy | 에이전트가 정책 실행 중 인터럽트 조건을 Python으로 직접 작성 (샌드박스, 6,000자, 검사당 VLM 2회 / 4초). **같은 에이전트 / 도구 / 프롬프트에서 호출 시간 대신 트립와이어**: XR 사람 있을 때 31.0 → 38.7, 접촉 없음 61.3 → 81.3, 에이전트 호출 30.3 → 19.4회 / 분. 실물 40회 25 vs 5. 학습 없음 |
| 8 | 2026-11-16 | ForceHarness | [2611.21099](https://arxiv.org/abs/2611.21099), [project](https://showlab.github.io/ForceHarness) | GPT-6 Astra (+ Sol, Fable 5.2 전이) | percep, action | 힘 프리미티브 12개 (접촉 이벤트에서 자동 종료) + 물리량을 불확실성과 함께 돌려주는 번역 계층. **같은 Astra에서 힘 유무**: 실물 3.3 → 90.0, HiddenPhys 62.1 → 96.4, ForceBench 70.0 → 87.5. 비용 −45%와 작은 모델 결과는 미확인. 접촉 작업 플러그인 후보 |
| 9 | 2026-10-04 | RobotUse | [2610.04929](https://arxiv.org/abs/2610.04929), [project](https://robotuse-team.github.io/) | Gemini 3.8 Flash (RobotUse 자체 모델인지 본문 확인 필요) | memory, cost, action | **서브에이전트 유무, 같은 모델 120회씩**: 45.0 vs 40.8, 총 토큰 4.9배 / API 비용 2.4배 절감. 파지 도구 제거 50.0 → 37.5 (CaP-X는 45.0 → 17.5). RoboLab 40개 태스크 45.0 (CaP-X 38.3). 플레이북 갱신은 연습 기반 (예산 보고 필요) |
| 10 | 2026-11-06 | A Controlled Study of Models, Skills, Feedback, and Curriculum | [2611.09030](https://arxiv.org/abs/2611.09030) | Opus 5 / 5.5, Sonnet 5, Fable 5.1, Astra, Sol, DeepSeek V4, Kimi K3 | verify, memory | 코딩 에이전트가 정책 코드를 쓰고 시뮬 피드백으로 2라운드 고친다. 실행 중에는 LLM 없음 → COAP처럼 **core 밖, transfer 격상 후보**. 631개 실험 / 28K 롤아웃, LLM 추론 $36.5k. 피드백 단위(에피소드 → 모션 → 스킬)와 공간 표현(결과만 → 물체 좌표계 + 부품 주석) ablation. 수치는 요약에서 왔으므로 미확인 |
| 11 | 2026-07-28 (v4 10-17) | Embodied Agents Take Control (MIP) | [2607.26148](https://arxiv.org/abs/2607.26148), [code](https://github.com/jianzhou0420/MIP) | 프런티어 14개 (Opus 5.5, Astra, Fable 5.1 등), 벤더 런타임 (Codex CLI, Claude Agent SDK) | action, cost | VLN. MCP 도구 2개(`observe`, `step`)만 주는 **최소 인터페이스**로 R2R-CE 82–83%. 같은 모델 인터페이스 ablation(Minimal / Waypoint / SLAM)과 런타임 교체 비교 (수치는 요약에서 왔으므로 미확인). OpenRUA와 함께 패턴 2(얇은 하네스) 검토 |

## Candidate: 노트 있음 (격하됨)

| 날짜 | 이름 | 노트 | 축 | 격하 사유 |
|---|---|---|---|---|
| 2026-07-20 | RoboHarness (Huang 외) | [노트](candidate-notes/2026-07-20_roboharness-huang.md) | subpolicy, memory | transfer (GPT-5.5와 학습된 정책 라우팅). subpolicy 축은 EBench(core)가, 전환 아이디어는 BATON(ablation 있음)이 더 강하게 커버함 |
| 2026-09-10 | 2AM | [노트](candidate-notes/2026-09-10_2am.md) | memory, subpolicy | transfer (Qwen 27B + 학습된 행동 모델). (v2 기준) 메모리 ablation 없음. **v3 (2026-11-30)에 메모리 ablation 추가 → 재검토 대상.** 엄격 성공률은 개선 없음. "메모리는 에이전트 쪽에" 아이디어는 Gamma와 EBench가 커버함 |
| 2026-09-29 | RoboHarness (Qu 외) | [노트](candidate-notes/2026-09-29_roboharness-qu.md) | percep, action | transfer (오픈 모델 Qwen). ablation 없음. 태스크별 사람 프롬프트라는 공정성 문제. percep 축은 K1, uni, AMP1, JustRUA가 같은 모델 대조로 커버함 |
| 2026-11-15 | A Matrix with Steps | [노트](candidate-notes/2026-11-15_matrix-with-steps.md) | verify, memory | LLM 로봇 루프 없음, 소규모 실험, 미출판 동반 논문에 의존. 검증 게이트 원칙은 Gamma(ablation)와 Reins가 커버함 |

## Candidate: 스크리닝 완료 (아카이브 기준 미달)

| 날짜 | 이름 | 출처 | 제어 모델 | 축 | 미달 사유 / 메모 |
|---|---|---|---|---|---|
| 2026-01-28 | FAEA | [2601.20334](https://arxiv.org/abs/2601.20334), [code](https://github.com/robiemusketeer/faea-sim) | Opus 4.5 (Agent SDK) | exec | 시뮬레이터 특권 상태(ground truth) 사용. Astra 이전 모델 |
| 2026-09 (v2 10-21) | HarnessPAI | [2609.29166](https://arxiv.org/abs/2609.29166) | 실행 중 LLM 없음 (π0.5 / WAM) | subpolicy, memory | transfer. 진화된 코드 하네스가 open-loop로 실행됨. 시드 중복 의심 |
| 2026-09 (코드 10-05) | HomeBody | [project](https://tml.stanford.edu/homebody/), [code](https://github.com/Stanford-TML/homebody) | GPT-6 Astra (기본), Claude Opus 5.5 (둘만 검증됨) | memory, action, safety | core 구조다. Unitree G1 휴머노이드가 Astra로 집을 탐색하고, Real2Sim 디지털 트윈과 공간 메모리를 만든 뒤 스킬(Navigate / Pick / Place / 서랍)로 long-horizon 가사를 한다. 하위 제어는 사전 학습 AMO. **논문이 없다** (arXiv 검색 0건, 2026-11-24). 성공률, 기준선, ablation이 없고 README에 "모델당 2회" 정도만 있다. 공개 코드와 논문 결과에 쓴 SuperOdometry 버전이 다르다. **논문 공개됨 (2612.36163, 2026-12-22) → 위 전체 검토 권장 표로 이동.** 아래는 논문 이전 기록이다. 실패 사유를 VLM에 돌려주는 스킬 계약, 기억 / 회상 스킬, 데드맨과 운영자 정지 요구는 memory / safety 축 참고 |
| 2026-09-09 | Show-Harness | [2609.10522](https://arxiv.org/abs/2609.10522) | Gemini 3.1 Pro (제로샷) / Qwen 2B FT | action, verify | 이산적인 시맨틱 행동 단위 + 플러그인 ablation이 있지만 Table 2와 ablation은 요약으로만 확인. 표본 20회. **재검토 후보**: JustRUA의 "시맨틱 연산은 손해"와 대비되는 결과 |
| 2026-09-17 | SafeHarness (Coding Agents with Harness for Safe Robot Control) | [2609.20822](https://arxiv.org/abs/2609.20822) | GPT-6 Astra (코딩 에이전트) | safety, action | `abs`만. 같은 에이전트 유무로 성공 81.2 vs 50.0, 충돌 회피 91.9 vs 34.4. 실행 중 가드가 아니라 계획 단계(장애물 바운딩 박스, 경로 후보, 사전 검증 후 재계획). 벤치마크와 표본 수 미확인. **axis-safety에서 본문 확인** |
| 2026-09-22 | Know Your Body (KnowBody) | [2609.28530](https://arxiv.org/abs/2609.28530) | 이름 없는 동결 VLM ("GPT6"는 미확인) | verify, memory | 모델명 미확인, 방법당 16회, 초기화와 혼재된 비교. 별도 증거 검토자, 바꿀 수 없는 안전 제약 S는 설계 참고용 |
| 2026-09-23 | RegenHarness | [2609.27612](https://arxiv.org/abs/2609.27612) | Qwen3-VL-Plus 등 | verify, safety, memory | 실험 없음 (프로토콜만 정의). 증거 게이트 커밋, 역할 분리 컨텍스트, 실패 시 닫히는 안전 거부는 **verify / safety 축 설계 참고** |
| 2026-09-24 | AdaHVLA | [2609.29204](https://arxiv.org/abs/2609.29204) | 런타임 Qwen3.7-Flash + VLA | subpolicy, verify | transfer. 하네스 코드를 LLM이 진화시키는 방식. 완료 확인과 복구 ablation 있음 (VLA 설정) |
| 2026-09-30 | Scale and Selection (하네스 진화) | [2609.39304](https://arxiv.org/abs/2609.39304) | GPT-5.6 Sol (Codex) + Xiaomi-Robotics-1 VLA 도구 | memory, verify | 하네스 자동 진화 연구 (연습 기반). 배치 크기와 Champion-Challenger 선택 ablation (LIBERO 51 → 67). 하네스 × 모델 2×2 (RoboCasa, 요약에서 옴). 진화 루프 설계는 SimplEvo / EmbodiedEvo와 비교 참고 |
| 2026-10-01 | OpenRUA | [2610.02459](https://arxiv.org/abs/2610.02459), [code](https://github.com/terminalworld/OpenRUA) | Opus 5 / GPT-6 Astra | action | core지만 하네스 요소 ablation 없음. 프리미티브 없이 ROS 2 터미널만 주는 "최소 인터페이스" 사례 (AMP1의 기본 하네스 결과와 같은 방향). ICLR 2027 채택, v0.33.4 (2026-12-27, 레포 기준). **재검토 후보** |
| 2026-10-03 | Refuses in Chat, Complies with Arms | [2610.14043](https://arxiv.org/abs/2610.14043) | Astra, Sol, Opus 5.5, Fable 5.1 등 7개 | safety, eval | 평가 연구 (하네스 없음). 같은 모델에서 인터페이스만 바꾸면 거부율이 텍스트 73–84% → 코드 / EEF / 관절 18–25%. 실물도 같음. **모델 거부는 안전 경계가 아니라는 근거**로 axis-safety 참고 |
| 2026-10-05 | Inspect Robots | [2610.06306](https://arxiv.org/abs/2610.06306) | Astra, Sol, Opus 5.5 등 | safety, eval | 평가 프레임워크. 가드(클리핑, 이동 거리 상한)와 위험 지시 거부 미니 벤치마크. ablation 없고 수치는 그림에만 있음. **safety 축과 평가 인프라 참고** |
| 2026-10-08 | Embodied Turing Machines (COAP) | [2610.12369](https://arxiv.org/abs/2610.12369) | 테스트 때는 모델 없음 (오프라인에서 Opus 5.5가 코드 작성) | percep, verify | 실행 경로에 LLM이 없어서 core 정의 밖. RoboDojo SR 70.24, Long 56.4. 상태를 코드 변수로 두고 근거를 반환하는 프리미티브는 참고용 |
| 2026-10-08 | SpatialHarness | [2610.12457](https://arxiv.org/abs/2610.12457) | GPT-6 Astra (동결) | percep | `abs`만. 실행과 동기화된 시뮬 장면에서 보조 시점을 렌더링한다. 같은 Astra로 플러그 삽입 26.7 → 66.7, 하노이 0 → 100. 실물 4개 태스크, 표본 수 미확인 |
| 2026-10-13 | ChunkAct | [2610.18874](https://arxiv.org/abs/2610.18874) | GPT-5.6 Sol (Codex) + 미세조정 π0.5 | exec, cost | 같은 모델로 Harness VLA와 비교: LIBERO-Pro 83.8 vs 78.8, 호출 2.9배 / 입력 4.4배 절감. 메모리를 오프라인에서 청크로 컴파일 (연습 기반). 표본 수 서술 모순 (10×10 = 800). 실행 단위 축 참고 |
| 2026-10-15 | Has GPT-6-Astra Achieved Embodied Intelligence? | [2610.22471](https://arxiv.org/abs/2610.22471) | Astra (System 2) + π0.5 등 | eval | `abs`만. SenseNova 등 대규모 평가 리포트 (12개 벤치마크, 8개 로봇). 시연 기반 인컨텍스트 학습 허용. 정량 비교는 본문 확인 필요 |
| 2026-10-18 | Compile Once, Run Cheap | [2610.25114](https://arxiv.org/abs/2610.25114), [code](https://github.com/Orillusion/embodied-skill-rsi) | 오프라인 작성 Opus 5.5 / Astra, 실행 중 DeepSeek-flash 또는 모델 없음 | cost, memory | 실행 경로에 프런티어 모델 없음 → core 밖. 스킬당 $4.29–8.22, 실행 중 에피소드당 $0.0003–0.0005. 수리(이전 증거 상속) vs 새로 작성 8/8 (p=0.004) |
| 2026-10-20 | RoboColiseum (Frontier LLMs Enter the World of Robotics) | [2610.27865](https://arxiv.org/abs/2610.27865) | Opus 5.5, Astra, Sol, Gemini 4 Argon (Agent2Act) | verify, percep, eval | 같은 하네스 교차 모델 비교 (Opus 76.3, Astra 76.0, Sol 70.9, Argon 66.9). Astra ablation(실행 편차 피드백, 깊이 질의, IK 등)은 조건당 10회 1번씩이라 근거가 약함. 피드백 제거 시 시간 +79% |
| 2026-10-21 | Externalise the Memory | [2610.30478](https://arxiv.org/abs/2610.30478), [code](https://github.com/TPEmist/AionGenos) | Gemma-4-31B + LoRA | memory | transfer (오픈 모델, 학습). 사전 등록 연구: 같은 가중치에 검색 메모리 15 → 49 (n=100), 증류 효과는 없음 (+1p). "경험은 가중치가 아니라 외부 메모리에" 근거로 axis-memory 참고 |
| 2026-10-28 | Unitree RobotSkills | [code](https://github.com/unitreerobotics/unitree_robotskills) | GPT-6 Astra (내비게이션 기본), Qwen3-VL, DeepSeek 등 | action, concur, safety | vendor (Unitree 공식 org). `SKILL.md` 기반 스킬 묶음(그림, 오목, 장기, 내비게이션, 마커 정리)으로 G1-D / R1-D / R1-7a에 연결한다. 논문과 정량 평가가 없다 (추론 20–30초 / 스텝 정도만 기재). 장기 수는 Fairy-Stockfish가 둔다. **safety 축 설계 참고**: 그리퍼 해제 전 사람의 명시적 확인(모델이 스스로 승인 생성 금지), LiDAR 반사 정지(0.45 m)와 감속 구역, 이동 거리 / 속도 상한, 모델 침묵 8초 후 정지 워치독, 재시도 횟수 제한. **concur 참고**: 움직이는 동안 추론 (명령 스트림 병합) |
| 2026-10-30 | REA | [2610.42053](https://arxiv.org/abs/2610.42053) | GPT-6 (Codex / Agents SDK) + 생성 프로그램 / VLA | concur, verify | 부분 학습(선택기 LoRA, 개발 롤아웃 기반 라우트 메모리). "실행 중인 정책은 두뇌를 기다리지 않는다". LIBERO-Pro 95.9 vs Agents SDK 94.7, 제어 시간 −17%. 경계 시점 완료 판정 게이트 +3.1p (시간 2.1배) |
| 2026-11-08 | When Coding Agents Get Arms (ArmedAgent) | [2611.11438](https://arxiv.org/abs/2611.11438) | Astra, Sol, GPT-6.1 Terra (Codex) | safety, eval | 평가 연구. 36개 태스크에서 거부 0%, 공격 성공률 72–94%, Astra 추론 강도가 높을수록 상승. 안전 장치 비교 없음. axis-safety 참고 |
| 2026-11-19 | Reasoning on Call (RoC) | [2611.26341](https://arxiv.org/abs/2611.26341) | GPT-6.1 Sol + FastWAM 정책 + 학습된 모니터 | concur, verify, subpolicy | transfer (모니터 학습). 에이전트 기준선은 Astra라 같은 모델 비교 아님. 정책 + 기록 + 모니터 ablation (5.9 → 63.7 → 98.1, RMBench). 정책 청크의 앞부분만 승인하는 인터페이스는 subpolicy 참고 |
| 2026-11-22 | Contact Harness | [2611.29377](https://arxiv.org/abs/2611.29377), [project](https://ntumars.github.io/ContactHarness/) | GPT-6 Astra | percep, action | `abs`만. 힘 / 촉각 기반 접촉 상태 판단 스킬 + 순응 제어. 비교 대상이 미세조정 VLA뿐이라 하네스 효과 분리 불가 (최대 68.3 vs 96.7). ForceHarness와 함께 검토 |
| 2026-11-23 | RoboHarness-Zero | [2611.30550](https://arxiv.org/abs/2611.30550) | Astra + 동결 VLA | subpolicy, verify | `abs`. VLA가 막힐 때만 VLM 개입. RoboCasa365 200개 장면 57.5 → 70.5, VLA 단독 성공의 90.4% 유지. 하네스 요소별 ablation 미확인. EBench, Embo-Harness와 비교 |
| 2026-11-25 | SEEK | [2611.33915](https://arxiv.org/abs/2611.33915) | GPT-6.2 Astra | memory, cost | `abs`. 시도 5회 후 80.8 vs 직접 제어 52.3, 모델 요청 −76.4%. 태스크별 연습 (M4–M5). SimplEvo 계열이 이미 커버 |
| 2026-11-30 | RoboVerify | [2611.40769](https://arxiv.org/abs/2611.40769) | DeepSeek-V4.1-Flash | verify | `abs+`. transfer. 후보 여러 개를 코드로 계산한 기하 증거로 검증해 하나를 고름. 증거 표를 빼면 32.5%. Astra와의 격차 83%를 메움. **검증 게이트 플러그인 참고** |
| 2026-12-01 | KARD | [2612.01893](https://arxiv.org/abs/2612.01893) | GPT-6 Astra | memory, percep | `abs`. RoboDojo 87.6 / SR 82.8, 태스크당 연습 중앙값 2회. 같은 모델 ablation 미확인 |
| 2026-12-02 | StageCraft (Rehearse Before You Act) | [2612.04330](https://arxiv.org/abs/2612.04330) | 미확인 | verify, safety | `abs`. 실행 전 재구성한 장면에서 리허설, 관측 신선도와 속도 한계 검사. 팔 이동 명령 −55.7%. 표본 46 |
| 2026-12-07 | Rehearse, Then Act | [2612.12095](https://arxiv.org/abs/2612.12095) | 미확인 (VLM) | safety, verify | `abs`. 디지털 트윈에서 계획을 돌려 보고 거부 / 수리. 13.3 → 93.3, SafeLIBERO 성공 + 안전 98.3. **axis-safety 참고** |
| 2026-12-08 | Kinex | [2612.12448](https://arxiv.org/abs/2612.12448) | GPT-6.2 Astra 등 | action, memory, cost | `abs+`. ROS 2 원시 기능만으로 RoboDojo 77.4 (84회뿐). RoboCasa 41 → 82는 연습 기반 |
| 2026-12-08 | Robota-RSI | [2612.13193](https://arxiv.org/abs/2612.13193) | Opus 5.5, GPT-6.2 Astra | memory | `abs`. Opus 5.5 9.1 → 49.4 (34개 태스크, 연습 기반). 하네스가 다른 모델로 그대로 전이 |
| 2026-12-09 | SpecRUA | [2612.14929](https://arxiv.org/abs/2612.14929) | DeepSeek-V4.1-Flash + Qwen 초안 모델 | **concur**, cost | `abs+`. transfer. 추론과 실행 중에 읽기 전용 도구 호출을 미리 실행. 지연 최대 −19.0%, 성공률 비슷. 장치별 제거 ablation 있음. **동시성 축의 격상 후보** (ACAP과 비교) |
| 2026-12-11 | PLAMI | [2612.19034](https://arxiv.org/abs/2612.19034) | 미확인 + 정책 | subpolicy, cost | `abs`. 정책 우선, 실패 시 에이전트 개입. +16.7p, 비용 3.6배 절감 |
| 2026-12-12 | Self-Shot ICL | [2612.20074](https://arxiv.org/abs/2612.20074) | GPT-6.2 Astra, Astra | memory | `abs`. 자기 성공 궤적을 시연으로 재사용, 40.9 → 53.8 (Memory 44.4 → 71.8). 성공 신호 없이 스트리밍 평가. 시연이 손해라는 RoboProbe D4와 대비 |
| 2026-12-13 | APXInf-RACE | [2612.20788](https://arxiv.org/abs/2612.20788) | GPT-6 Astra + 동결 VLA | cost, subpolicy | `abs`. 클라우드 / 에지 라우팅으로 성공당 Astra 호출 4.9–14.0배 절감 |
| 2026-12-14 | Uni-MapX | [2612.22483](https://arxiv.org/abs/2612.22483) | GPT-6.3 Astra, Gemini 4 Neon | percep | `abs+`. RGB만으로 만든 3D 점 지도를 공유 상태로. RoboDojo 98.7% (레이아웃 5개, 자체 실행). 하네스 ablation은 찾지 못함 |
| 2026-12-14 | AtomHarness | [2612.22959](https://arxiv.org/abs/2612.22959) | 미확인 + 동결 π0.5 | exec, subpolicy, cost | `abs`. 원자 동작마다 해석적 프리미티브 / VLA 배정, LLM은 복구 때만. Harness VLA와 같은 성공에 호출 1/7 |
| 2026-12-14 | Auto-Insert | [2612.22108](https://arxiv.org/abs/2612.22108) | Astra (Codex, 오프라인 작성) | verify, action | `abs+`. 실행 중 LLM 없음 → core 밖. "보정된 데이터만 쓰라" 원칙으로 6/10 → 10/10 |
| 2026-12-15 | RehearseBot | [2612.24939](https://arxiv.org/abs/2612.24939) | 미확인 | verify, safety | `abs`. 형식 명세로 리허설 검사. long-horizon 75 vs 40, ManiGuard 안전 성공 68.3 |
| 2026-12-16 | XR-Harness | [2612.26417](https://arxiv.org/abs/2612.26417) | Astra, GPT-6.3 Astra, DeepSeek-V4.1-Flash | concur, action, cost | `abs+`. RoboDojo SR 69.3 / 92.2 / 37.7 (모델 비교). **Astra의 되돌릴 수 없는 실패 중 61.8%가 이른 완료 판단** (패턴 6). 하네스 요소별 성공률 ablation 미확인. [code](https://github.com/X-Square-Robot/xr-harness) |
| 2026-12-16 | StreamRUA | [2612.26902](https://arxiv.org/abs/2612.26902) | 미확인 | concur, safety | `abs`. 생성과 동작을 겹치고, 대기 명령을 실행 직전 현재 상태로 검사 (작은 이탈은 보정, 큰 이탈은 중단). 명령 신선도 검사는 설계 참고 |
| 2026-12-20 | InfiniRUA | [2612.32891](https://arxiv.org/abs/2612.32891) | PEAR (Qwen3.8-27B) | memory, concur | `abs+`. transfer. 비동기 컨텍스트 압축. 10시간 세션, 56 vs 49 / 80. 오래된 지시를 인용하는 실패 사례 |
| 2026-12-23 | The Harness | [2612.39739](https://arxiv.org/abs/2612.39739) | DeepSeek V4.1 Flash 기본 | safety, exec, subpolicy | `abs+`. 매 스텝 도는 가드 코드 + 모든 명령을 검사하는 고정 방패. Max 72.1은 태스크별로 컴파일한 프로그램. 접촉 가드가 0.56초 먼저 정지. [code](https://github.com/EvolvingLMMs-Lab/the-harness) |
| 2026-12-23 | SKIM (Selection, Not Compression) | [2612.39037](https://arxiv.org/abs/2612.39037) | 동결 에이전트 (모델 확인 필요) | memory, cost | `abs`. 이미지 / 계획 / 피드백 / 경험을 따로 점수 매겨 선택. 토큰 −53%, 성공 +8.3p. 학습 없는 버전(SKIM-Zero)의 단독 효과가 확인되면 **재검토** |
| 2026-12-23 | WorldRUA | [2612.38306](https://arxiv.org/abs/2612.38306) | 미확인 | percep, memory | `abs`. 세션을 넘어 유지되는 장면 모델에서 시행착오. RoboTwin 90.6 vs 85.0. HERON-WorldRUA와 다른 논문 |
| 2026-12-24 | When Should RUAs Forget? | [2612.41181](https://arxiv.org/abs/2612.41181) | Fast-RUA, CaPtain-4B (학습된 오픈 모델) | memory, verify | `abs+`. transfer. 같은 상태에서 대화 유지 / 삭제: 놓쳤을 때 삭제 +44.3p, 잘 쥐고 있을 때 −42.0p. **물리 상태가 바뀌면 옛 대화를 버린다는 메모리 규칙의 통제 근거 → 격상 후보** |
| 2026-12-24 | Auriga-Atom | [2612.40608](https://arxiv.org/abs/2612.40608) | Auriga + 학습된 행동 모델 | subpolicy, cost | `abs`. 아카이브된 Auriga의 후속. 16개 태스크 800회 49.5 → 52.3, 토큰 −14.1%. 학습된 하위 정책이라 transfer |
| 2026-12-27 (등재) | Galbot-RUA | [리더보드](https://robodojo-benchmark.com/leaderboard), [롤아웃 영상](https://robodojo-benchmark.com/leaderboard/rollouts/Galbot_RUA?bench=sim) | 미공개 | 미상 | 논문, 코드 없음 (2026-12-28 검색 기준). 모델, 도구, VLA 사용 여부, 비용 모두 미공개라 축 근거가 없음. RoboDojo 에이전트 트랙 공식 평가 **점수 96.72 / SR 95.65** (34개 태스크, Open 제외)로 1위이고 규칙 위반 표시(`*`) 없음. Gen 93.83, Precision 97.50, Long 92.25, Memory 99.00. 약점: fill_egg_holder 64, pack_objects_into_box 74. Harness²와 같은 회사가 관여하지만 같은 시스템이라는 근거는 없음. **재검토 조건**: 코드 / 설정 또는 기술 보고서 공개 (규칙상 등재 후 3일, 약 2026-12-30) |
| 2026-11-24 | Skill Envelope (VLAs Execute, Code Recovers) | [2611.32245](https://arxiv.org/abs/2611.32245) | 동결 π0.5 + 코드 | subpolicy, recovery | `abs`. LLM 자율 지휘는 향후 과제라 core 밖. VLA가 쓸고 가는 부피를 재서 이음매 충돌을 예측: 3–4단계 체인 29.7 → 93.8. **이음매 검사 도구**로 설계 참고 |
| 2026-11-27 | RALLY | [2611.37676](https://arxiv.org/abs/2611.37676) | Sonnet 5.5, Fable 5.2 (정책 코드 작성) | memory, verify | `abs`. 다른 에이전트가 환경 변형을 제안해 코드 정책을 단련. ASPIRE +19.9p 등 기존 하네스에 끼움. 연습 기반이고 코드 정책 개발 쪽 |
| 2026-12-01 | TouchMem | [2612.01109](https://arxiv.org/abs/2612.01109) | 미확인 (CaP-X 기반) | percep, memory | `abs`. 촉각 기록과 스킬 메모리. 자체 벤치마크 8개 태스크 |
| 2026-12-02 | ReSOAR | [2612.02952](https://arxiv.org/abs/2612.02952) | 미확인 | concur, safety | `abs`. 계획은 한 번만 세우고 반사와 인터럽트는 코드로 처리. 초록에 수치 없음. 인터럽트 계층은 동시성 설계 참고 |
| 2026-12-03 | CARE-VLA | [2612.05148](https://arxiv.org/abs/2612.05148) | GPT-5.5 (Codex) + 동결 VLA | memory, subpolicy | `abs+`. 스텝 단위 경험 검색. Harness VLA 발표 수치 대비 +8.1 / +3.6p, 같은 실행 비교는 아님 |
| 2026-12-04 | Genie Master-Harness | [2612.06958](https://arxiv.org/abs/2612.06958) | 미확인 | concur, memory, subpolicy | `abs`. 벤더(AgiBot 계열로 보임, 확인 필요). 지속 다중 로봇 작업용 프로토콜(EEP). RoboDojo SR 56.42. 정책을 함께 학습 |
| 2026-12-07 | R²SI | [2612.11024](https://arxiv.org/abs/2612.11024) | GPT-6 Astra | memory, exec | `abs+`. 공유 지침과 도구를 태스크 간에 개정. 56.69 → 70.85 (연습 기반), 개정에서 뺀 8개 태스크 SR 60.00. 헤드라인 비교는 시스템 전체 비교. 시연 / 지침 제거 짝 비교가 있어 메모리 축 보강 때 재검토 |
| 2026-12-08 | FlashRUA | [2612.13580](https://arxiv.org/abs/2612.13580) | 미확인 (로컬 7B 옵션) | concur, exec, cost | `abs`. 행동 큐 + 2단 정지 감시로 호출 3.6–3.8회 / 성공. 같은 기기의 Fast-RUA 대비 +27.5p. 7B 학습 부분은 범위 밖 |
| 2026-12-08 | Observation-Guided Coordination (HexaShell + Monitor) | [2612.12633](https://arxiv.org/abs/2612.12633) | GPT-6 Astra + VLA | subpolicy, verify | `abs+`. **아카이브된 HexaShell 기반**. 시각 Monitor로 VLA에서 기하 도구로 넘겨줌. RoboCasa 50개 태스크 66.13 (노트 없음) / 85.60 (스킬). Monitor만 뺀 비교는 찾지 못함 |
| 2026-12-08 | PreFlight | [2612.12919](https://arxiv.org/abs/2612.12919) | GPT Astra (medium) + 동결 VLA | subpolicy, action | `abs`. 에이전트의 공간 추론을 VLA 샘플링 비용으로 변환. **짝 비교에서 VLA 단독과의 차이가 잡음 범위** (부정 결과) |
| 2026-12-09 | PRUDENT-Nav | [2612.14496](https://arxiv.org/abs/2612.14496) | 미확인 | verify, memory | `abs`. 도착 검증 실패를 다음 탐색에 반영. ablation 있음. ATHENA의 '검증 이득 없음'과 상충하는지 확인 |
| 2026-12-10 | BodyHarness | [2612.16041](https://arxiv.org/abs/2612.16041) | 미확인 + 학습된 모션 전문가 | subpolicy, verify | `abs`. transfer. 월드 모델로 모션을 미리 보고 VLM이 수정 |
| 2026-12-10 | OpenSauce (From My Robot to Yours) | [2612.17072](https://arxiv.org/abs/2612.17072) | 미확인 (코딩 에이전트) | memory, action | `abs`. 플랫폼과 무관한 스킬과 환경 MCP를 분리. sim-to-sim 41.1 → 93.3, 토큰 −29.8–47.7%. 개발 시점 전이라 실행 중 제어자가 아님. **스킬 / 환경 분리는 확장성 설계 참고** |
| 2026-12-11 | ReCaP | [2612.17848](https://arxiv.org/abs/2612.17848) | Qwen3.8-27B (실행), DeepSeek-V4.1-Flash (작성) | recovery, cost, concur | `abs+`. transfer. 컴파일된 코드 + 무토큰 감시자 + 필요할 때만 LLM 복구. **재개 가능한 단계 계약과 반납 지시를 함께 써야** 80%가 중간 단계로 제어를 돌려준다. 평시 출력 토큰 1 / 11.5. 복구 축 설계 참고 |
| 2026-12-14 | Bayesian-RUA | [2612.22791](https://arxiv.org/abs/2612.22791) | Fast-RUA (학습된 오픈 모델), PyRUA-Lean 전이 | percep, recovery | `abs`. transfer. 깊이 오차를 확률로 다루는 제어층. **아카이브된 PyRUA-Lean에 학습 없이 끼워 +20.4p**. 보정 오차 대응 플러그인으로 참고 |
| 2026-12-14 | Emerge-ICL (RUA-ICL) | [2612.22199](https://arxiv.org/abs/2612.22199) | GPT-6 Astra + 동결 VLA | verify, subpolicy, cost | `abs+`. 제안 경로를 영상에 그려 검토한 뒤 실행 길이를 정함. 10개 태스크 69.90 vs 62.60. 미리 보기와 검토를 함께 뺀 변형의 손실이 가장 큼, 호출은 −40.9% |
| 2026-12-14 | LinkAgent 1.0 | [2612.22771](https://arxiv.org/abs/2612.22771) | 미확인 | concur, memory | `abs`. 다중 사용자 대화와 long-horizon 실행을 병렬 에이전트로 분리. 전체 시스템 비교만 |
| 2026-12-16 | COHERE | [2612.27471](https://arxiv.org/abs/2612.27471) | 미확인 | concur, memory | `abs`. 실행 / 복원 에이전트 + 비동기 성찰로 실물 5대, 200 로봇-시간 무개입. 통제 비교는 초록에 없음 |
| 2026-12-18 | Etak | [2612.30218](https://arxiv.org/abs/2612.30218) | 미확인 VLM + VLN 모델 | memory, verify, subpolicy | `abs`. 원본 궤적을 의미 구역으로 연결하는 내비게이션 메모리. 원본 기록 우선이라는 우리 메모리 결론과 같은 방향 |
| 2026-12-21 | HoloAgent-1 | [2612.35204](https://arxiv.org/abs/2612.35204) | 미확인 + HWM-0 | concur, subpolicy | `abs`. 다중 로봇 지휘. 정책 단독 대비 SR 41.72 → 51.18 (RoboDojo 2,100회). 학습된 하위 정책 중심 |
| 2026-12-21 | LiveRUA | [2612.34811](https://arxiv.org/abs/2612.34811) | 오픈 9B / 27B 계획자 + LoRA 감시자 | concur, safety | `abs`. transfer (감시자 학습). 20–30 Hz로 말과 교란에 끼어들고 부드럽게 정지. 개입 지연 156.8–229 ms. 중단 후 변수 보존은 설계 참고 |
| 2026-12-21 | RING-Nav | [2612.34244](https://arxiv.org/abs/2612.34244) | 미확인 | memory | `abs`. 도구 전이 결과를 경험 그래프로 검색하는 내비게이션 하네스. 초록에 수치 없음 |
| 2026-12-21 | TreeHarness | [2612.34417](https://arxiv.org/abs/2612.34417) | 미확인 + WAM | recovery, subpolicy | `abs`. 실패를 네 층 중 하나로 귀속해 되돌아감. 상태 복원 없이 78.7, 복원하면 90.6 (**복원은 시뮬레이터 특권**) |
| 2026-12-22 | TempoPlan | [2612.36513](https://arxiv.org/abs/2612.36513) | GPT-6 luna, DeepSeek4.1-Flash (실행) | cost, exec | `abs`. 강한 모델이 만든 프로그램을 첫 성공에서 동결하고 저가 모델이 실행. 실험실 11개 태스크 50.8 / 72.0 |
| 2026-12-23 | OpenXNav | [2612.39195](https://arxiv.org/abs/2612.39195) | 미확인 | action, percep | `abs`. 실외 16회, 5.27 km. '과한 하네스가 모델을 제약한다'고 주장하나 초록에 통제 비교 없음 |
| 2026-12-24 | LoopRUA | [2612.40549](https://arxiv.org/abs/2612.40549) | 코딩 에이전트 (미확인) | memory | `abs`. PhyRC 2027 1단계 우승. 사람 감독 아래 단일 태스크 개발 |
| 2026-12-24 | STARS* | [2612.40330](https://arxiv.org/abs/2612.40330) | GPT-6.2 Astra (감사: Fable 5.2) | memory, percep | `abs`. 실물 메인보드 분해. 연습한 보드 100%, 처음 보는 보드 64.6%, 토큰 −50%. 다른 모델이 정보 누출을 감사하는 절차는 연습 프로토콜에 참고 |
| 2026-12-25 | ImiAgent | [2612.41945](https://arxiv.org/abs/2612.41945) | GPT-6 Sol | memory, percep | `abs`. 시연의 기하 관계를 옮김. RoboDojo 4개 태스크의 초기 결과 |
| 2026-12-26 | CRANE | [2612.42946](https://arxiv.org/abs/2612.42946) | 미확인 (본문에서 '동결 VLM'까지만 확인) | action, safety | `abs+`. 손목 카메라 하나, 물체당 시연 1회로 SO-101 실물 120 / 150. **안전 한계를 손으로 끌어 기록한 작업 영역에서 얻는다**. 모델명이 확인되면 재검토 |
| 2026-12-27 | E5prit | [2612.43366](https://arxiv.org/abs/2612.43366) | GPT-6.3 Astra + 학습된 4D WAM | verify, recovery, cost | `abs+`. 행동 전후를 같은 물리 계약으로 검사하고 위반 때만 LLM 호출 (에피소드의 1.8%). 규칙 기반 4D 상태 추가 54.2 → 78.1, WAM 추가 92.8 (누적식, 6개 태스크). WAM 학습 때문에 transfer지만 **실행 전후 계약은 검증 축에서 재검토 가치가 큼** |
| 2026-12-29 | RoSTA-0.1 | [2612.46256](https://arxiv.org/abs/2612.46256) | 미확인 (동결 멀티모달 모델) | safety, action | `abs`. 봉합 시뮬에서 12단계 완료 9 / 12, 안전 위반 없는 통과 6 / 12. 완료와 안전을 따로 보고하는 방식이 참고됨 |
| 2026-11-23 | RoboThink | [2611.30111](https://arxiv.org/abs/2611.30111) | Opus 5.5 + 추가 학습한 VLA | subpolicy, recovery | `abs` (HTML 없음). 에이전트의 지시와 움직임 피드백을 VLA가 따르도록 학습. 일정한 밀림에서 LIBERO 0.09 → 0.87. 정책 학습이 필요해 transfer |
| 2026-11-25 | SimpleUAV | [2611.34115](https://arxiv.org/abs/2611.34115) | 동결 VLM (미확인) | percep, verify | `abs`. 지도와 학습 없는 최소 드론 탐색 에이전트. UAV-ON 23.80 → 41.61. 드론이라 우선순위 낮음 |
| 2026-11-27 | COMPASS | [2611.37941](https://arxiv.org/abs/2611.37941) | VLM 에이전트 (미확인) | subpolicy, concur | `abs`. 실행 전에 에이전트 판단을 퍼텐셜 필드로 컴파일해 VLA 행동을 고르고 고침. 실행 중 호출 0회. 실물 4개 태스크 6.7 → 76.7. 모델명 확인되면 재검토 |
| 2026-11-29 | ATLAS | [2611.39194](https://arxiv.org/abs/2611.39194) | 미확인 | action, percep | `abs`. 사람 영상 하나로 휴머노이드 전신 동작을 편집. 온라인 RL 포함이라 transfer |
| 2026-11-30 | Coarse Intent, Fine Physics | [2611.40988](https://arxiv.org/abs/2611.40988) | GPT-6 Astra + 학습된 월드 모델 | verify | `abs+`. 월드 모델의 예측을 화면에 그려 에이전트에게 돌려줌. Push-T 21개에서 10 / 12 → 16 / 21 (두 번 실행). 입력 토큰 3.7–4.6배. 과제가 하나라 보류 |
| 2026-11-30 | LabApprentice | [2611.40568](https://arxiv.org/abs/2611.40568) | Opus 5.5 (Claude Code) | memory, verify | `abs+`. 실물 실험실. **계측기를 단계별 검증기로 사용**하고 도구와 노트를 쌓음. 첫 실행 대비 시간 −22–59%. 빈 저장소 대조군이 태스크당 1회뿐이라 보류. 검증기 아이디어는 design-notes 후보 |
| 2026-11-30 | WB-RSI | [2611.41697](https://arxiv.org/abs/2611.41697) | 미확인 | memory, percep, verify | `abs`. 휴머노이드 G1 하네스의 배치 간 자기 개선. 실물 5개 태스크 평균 90% |
| 2026-12-01 | Mixture of Policies (BEHAVIOR-1K 2026) | [2612.00939](https://arxiv.org/abs/2612.00939) | Claude Code + π0.5 | subpolicy | `abs`. 태스크별로 정책을 골라 쓰는 대회 출품. 코딩 에이전트가 쓴 래퍼만으로 15개 태스크 11 → 81 / 150. 공개 인스턴스로 선택함 |
| 2026-12-02 | ActiveMoMa | [2612.03729](https://arxiv.org/abs/2612.03729) | 증류한 8B (교사 미확인) | recovery | `abs`. 실패 지점에서 재시도 후보를 실제로 실행해 재시도 / 재계획을 학습. **실패의 대부분은 재시도로 풀 수 없다**는 관찰이 복구 축에 참고됨 |
| 2026-12-05 | SEER | [2612.09158](https://arxiv.org/abs/2612.09158) | VLM 플래너 3종 + 정책 6종 (동결) | concur, verify, safety | `abs`. 고정 간격 재계획의 98.8%가 같은 하위 목표를 반복. 물체 상태 추정이 바뀔 때만 플래너 호출. **학습이 없어 본문 확인 후 격상 검토** |
| 2026-12-05 | Social Harness | [2612.08766](https://arxiv.org/abs/2612.08766) | 미확인 | memory, eval | `abs`. 사회적 로봇 하네스의 자기 개선. 같은 입력을 옛 / 새 하네스에 재생해 비교하는 절차가 참고됨. 참가자 6명 |
| 2026-12-05 | SteeringRSI | [2612.08756](https://arxiv.org/abs/2612.08756) | 미확인 + 동결 정책 | subpolicy, memory | `abs`. 정책을 조정하는 방법을 스킬로 쌓아 재사용. LIBERO-Pro, RoboDojo |
| 2026-12-06 | SParseToBody | [2612.09664](https://arxiv.org/abs/2612.09664) | 프런티어 멀티모달 (미확인) | action, verify | `abs`. 여섯 키포인트 곡선만 계획하고 전신 제어는 동결 제어기에 맡김. 시연 22개 태스크 |
| 2026-12-10 | LoopROS | [2612.16642](https://arxiv.org/abs/2612.16642) | 미확인 | memory, recovery | `abs`. RoboDojo 80.33%, 1위 주장. 시연을 해석해 제약으로 사용. 모델과 트랙이 확인되면 재검토 |
| 2026-12-13 | AGenCode | [2612.20951](https://arxiv.org/abs/2612.20951) | VLM 코딩 에이전트 (미확인) | exec | `abs`. 신경망 없는 폐루프 코드 정책을 합성해 손 조작과 휴머노이드 제어. 실행 중 LLM 없음 |
| 2026-12-13 | Nav-RUA | [2612.20497](https://arxiv.org/abs/2612.20497) | DeepSeek-V4.1-Flash | memory, action, percep | `abs+`. 내비게이션 네 종류를 MCP 서버 하나와 장면 지도로 처리. OpenNav-100 63.0. **저자가 통제 ablation이 없다고 명시** → 미달 |
| 2026-12-13 | RTGR | [2612.20904](https://arxiv.org/abs/2612.20904) | LLM 코딩 에이전트 (미확인) | memory, recovery | `abs`. 계획이 거듭 거부되면 실패한 구간만 사람에게 시연을 요청해 스킬 코드로 저장 |
| 2026-12-16 | Fast Monitor, Slow Agent | [2612.26338](https://arxiv.org/abs/2612.26338) | Qwen3.5-9B FT 감시자 | concur, recovery | `abs`. 코드 정책을 언제 멈출지 학습한 감시자. 오프라인 재현율 19.82 → 96.40. 폐루프는 사례 1건 |
| 2026-12-20 | Embodied Hygiene Inspection | [2612.33665](https://arxiv.org/abs/2612.33665) | Claude Opus 5.5 등 | percep | `abs`. 실물 현장. 지도로 정한 목표를 VLM이 현장 영상으로 고침: 8곳 중앙값 168 → 13 mm |
| 2026-12-20 | Free-RUA | [2612.32974](https://arxiv.org/abs/2612.32974) | Qwen3.8-27B, InternVL3.5-14B | percep, cost | `abs+`. 학습 없는 3D 위치 지정 제어기. 같은 모델의 Fast-RUA 65.0 vs 70.0, 시간 −31.7%. 프런티어 모델 결과가 없고 태스크 물체 이름이 프롬프트에 들어감 |
| 2026-12-21 | AALS-1T | [2612.35284](https://arxiv.org/abs/2612.35284) | 미확인 | memory | `abs`. 사람 시연 하나에서 부족한 스킬을 찾아 시뮬에서 연습. 태스크 하나 |
| 2026-12-21 | AsyncRUA (Keep Moving, Robot) | [2612.35234](https://arxiv.org/abs/2612.35234) | 오픈 RUA (미확인) | concur, cost | `abs`. 실행 중에 다음 명령을 미리 만들고 새 관측으로 고침. 성공률은 비슷하고 멈춤이 줄어듦. 추측 디코딩이 필요해 API 모델에는 일부만 적용 |
| 2026-12-21 | PreAct | [2612.34891](https://arxiv.org/abs/2612.34891) | GPT-6.1 Sol + 학습된 힘 예측 모델 | verify, percep | `abs+`. **프롬프트와 시각 입력을 고정하고 예측만 숨긴 비교**: RoboDojo 접촉 태스크 5개 진행률 20.8 → 42.2, 실물 30 → 70%. 학습된 도구라 transfer. E5prit와 함께 재검토 |
| 2026-12-22 | VSAP | [2612.36946](https://arxiv.org/abs/2612.36946) | 오프라인 에이전트 (미확인) | action, exec | `abs`. 에이전트는 시각 서보 과제 명세만 쓰고 고정된 MPC가 실시간 실행. LIBERO-Dynamic SoTA 주장 |
| 2026-12-24 | LabWM | [2612.43759](https://arxiv.org/abs/2612.43759) | GPT-6.2 / 6.3 Astra | memory, action | `abs`. 실험실 플랫폼. 시뮬 조작 49개 태스크에서 연습으로 73.5 → 77.6. 하네스 요소 분리는 확인하지 못함 |
| 2026-12-25 | EvoPMG-Nav | [2612.42242](https://arxiv.org/abs/2612.42242) | 동결 VLA | memory, recovery | `abs`. 물리 지도 그래프와 시도 기록으로 45.0 → 81.4. LLM이 상위 제어자가 아니라 transfer |
| 2026-12-29 | DuoRUA | [2612.46803](https://arxiv.org/abs/2612.46803) | Qwen3-VL-2B, Fast-RUA-9B | concur | `abs+`. 말하면서 움직이고 듣는 하네스. 다음 단계를 먼저 말하면 잘못된 첫 선택 뒤 정시 성공 44.0 → 67.8. 합성 음성과 시뮬 사람 |
| 2026-12-29 | Instant-RUA | [2612.46283](https://arxiv.org/abs/2612.46283) | Qwen3.8-27B 추정 (Fast-RUA와 동일 모델) | memory, cost | `abs+`. 성공한 프로그램을 접촉별로 정렬해 재사용하고 실패할 때만 LLM 호출. 368개 시작 상태에서 82.6 → 95.9, 8.44배 빠름. 모델이 오픈이라 보류하지만 **재사용의 지연 이득 근거로 강함** |

## Candidate: 미검증 (`found`)

| 날짜 | 이름 | 출처 | 비고 |
|---|---|---|---|
| 2026-03 | RoboHarness: Memory-Augmented Policy Harness for VLA Robustness | [2603.24060](https://arxiv.org/abs/2603.24060) | 이름이 같은 다른 논문 |
| 2026-05 | Affordance Agent Harness | [2605.00663](https://arxiv.org/abs/2605.00663) | |
| 2026-06 | RATs | [2606.19419](https://arxiv.org/abs/2606.19419) | 프로그램 / 교훈 라이브러리 |
| 2026-06 | RHO | [2606.16458](https://arxiv.org/abs/2606.16458) | |
| 2026-06 | PACE | [2606.08106](https://arxiv.org/abs/2606.08106) | |
| 2026-06 | Analytic Concept-Centric Memory for Agentic Embodied Manipulation | [2606.29774](https://arxiv.org/abs/2606.29774) | memory |
| 2026-07 | Harness VLA | [2607.08448](https://arxiv.org/abs/2607.08448) | 메모리 기반 에이전트로 동결 VLA를 조종 (BATON의 기반) |
| 2026-08 | Zetta ζ | [2608.16590](https://arxiv.org/abs/2608.16590) | 자기 진화 하네스 |
| 2026-08 | Skill-harness evolution | [2608.11350](https://arxiv.org/abs/2608.11350) | |
| 2026-08 | Recursive Experiential-Working Memory Evolution for Long-Horizon Agent Harnesses | [2608.24876](https://arxiv.org/abs/2608.24876) | 일반 에이전트 메모리 |
| 2026-09 | Harness Robotic OS | [2609.11225](https://arxiv.org/abs/2609.11225) | 작업 / 에피소드 / 의미 메모리, 4족 로봇 |
| 2026-09 | Agent as Policy | [2609.12541](https://arxiv.org/abs/2609.12541) | |
| 2026-09 | Transferring the Intelligence of VLMs to Robotic Control | [2609.22966](https://arxiv.org/abs/2609.22966) | RoboDojo 평가 |
| 2026-09 | Generalizing Manipulation Skills with a Local Coding Agent | [2609.26499](https://arxiv.org/abs/2609.26499) | |
| 2026-09 | RACaP | [2609.29394](https://arxiv.org/abs/2609.29394) | |
| 2026-09 | RoboICL | [2609.34261](https://arxiv.org/abs/2609.34261) | |
| 2026-09 | RoboHarn-Evo | [2609.37583](https://arxiv.org/abs/2609.37583) | |
| 2026-09 | Skill-Level Memory for Partially Observable Manipulation | [2609.38886](https://arxiv.org/abs/2609.38886) | |
| 2026-10 | PhysEvo | [2610.08995](https://arxiv.org/abs/2610.08995) | |
| 2026-10 | AgenticRoboRL | [2610.28589](https://arxiv.org/abs/2610.28589) | training |
| 2026-10 | Gemini 4 Argon for Robotics | Google 개발자 블로그 | vendor, Gemini 리포트에만 등장 |
| 2026-10 | ROBOTIS AI Worker + Codex | 벤더 문서 | vendor |
| 2026 | AgileX PiPER + Astra | 벤더 블로그 | vendor |
| 2026-11 | Training Reasoning Models in Simulation to Natively Use Real Robots | [2611.18562](https://arxiv.org/abs/2611.18562) | 하네스 없는 대조군 |
| 2026-11 | AgentRoboCritic | [2611.26613](https://arxiv.org/abs/2611.26613) | |
| 2026-09 | Make Code as Policy Great Again | [2609.39018](https://arxiv.org/abs/2609.39018) | 프런티어 에이전트가 로봇 도구를 작성 / 진화. 우리 소스 3개 인용. **HexaShell의 전신 (HexaShell-0.5 / URAI), ICLR 2027 채택** (HexaShell 레포 README) |
| 2026-09 | Spotter | [2609.36808](https://arxiv.org/abs/2609.36808) | 임베디드 모델이 주도하고 VLM이 성찰 |
| 2026-10 | Embodied Playground | [2610.27039](https://arxiv.org/abs/2610.27039) | long-horizon 에이전트 로봇 벤치마크. 우리 소스 3개 인용 |
| 2026-11 | DiMuRe | [2611.04226](https://arxiv.org/abs/2611.04226) | 진단 기반 다층 복구 (recovery 축) |
| 2026-11 | InteractVLA | [2611.22584](https://arxiv.org/abs/2611.22584) | VLA를 에이전트의 대화형 도구로 (subpolicy 축) |
| 2026-11 | Alignment Drives Reuse | [2611.26376](https://arxiv.org/abs/2611.26376) | 이질적 경험에서 robot-use 에이전트 학습 |
| 2026-11 | Embodied-Harness (RSI) | [2611.27689](https://arxiv.org/abs/2611.27689) | 재귀적 자기 개선 하네스. Embo-Harness(2611.31201)와 다른 논문 |
| 2026-11 | EvoTER | [2611.27797](https://arxiv.org/abs/2611.27797) | 도구 사용 경험과 성찰로 진화 |
| 2026-11 | RoboWild | [기술 보고서 (HF)](https://huggingface.co/datasets/xlangai/RoboWild) | xlangai. Awesome-Agentic-Robots에만 등장 |
| 2026-11 | Gemini Hydrogen for Robotics + Antigravity 플러그인 | [code](https://github.com/google-deepmind/robotics-antigravity-plugin) | vendor (Google DeepMind). 기존 "Gemini 4 Argon for Robotics" 행과 관계 확인 필요. 2026-12-18 플러그인 5개로 분리 (v0.2.0) |
| ? | GO-3 Nano Preview, Q0-Preview | RoboDojo 리더보드 | 상위 엔트리, 출처 미확인 (리더보드는 JS 렌더링이라 2026-11-25 자동 조회 실패). PyRUA-Lean은 전체 검토 권장으로 이동 |
| 2026-11 | Skeptic | [2611.33560](https://arxiv.org/abs/2611.33560) | 측정된 결과로 스킬 승격을 통제하는 학습 없는 프로토콜 (모델 미확인) |
| 2026-11 | RegHarness | [2611.33739](https://arxiv.org/abs/2611.33739) | 스텝 / 스킬 두 단계의 2×2 ablation, 저가 모델 |
| 2026-11 | LEAP | [2611.36564](https://arxiv.org/abs/2611.36564) | 실행 가능한 행동 집합을 Lean 4로 쓰고 실행 전 검사 (safety) |
| 2026-12 | SnowBall (Robots Should Not Start Over) | [2612.05284](https://arxiv.org/abs/2612.05284) | 기억 에이전트 + 적용 조건 |
| 2026-12 | ANCHOR | [2612.02981](https://arxiv.org/abs/2612.02981) | 내비게이션 + 모바일 조작 실행 런타임, 결정론적 전이 규칙 |
| 2026-12 | Evidence-Grounded Trajectory Diagnosis | [2612.05648](https://arxiv.org/abs/2612.05648) | 하네스 개선용 궤적 진단 |
| 2026-12 | PyRUA-Coder 1.0 | [2612.17172](https://arxiv.org/abs/2612.17172) | 학습된 27B. 아카이브된 PyRUA-Lean의 후속 |
| 2026-12 | ForceDuplex | [2612.36391](https://arxiv.org/abs/2612.36391) | 힘 기반 전이중 제어, 반이중 38.9 vs 90.0 (모델 미확인) |
| 2026-12 | AstraBrain-Agent | [2612.30173](https://arxiv.org/abs/2612.30173) | 실물 로봇, 이벤트 메모리와 출력 소유권 (concur) |
| 2026-12 | Obs2Act | [2612.40783](https://arxiv.org/abs/2612.40783) | 도구와 경험의 공진화 |
| 2026-12 | A Cross-Embodiment Agent for Humanoid Loco-Manipulation | [2612.35138](https://arxiv.org/abs/2612.35138) | GPT-6.3 Astra, 145개 태스크 중 72개 |
| 2026-12 | MobileRUA | [2612.14377](https://arxiv.org/abs/2612.14377) | GPT-6.2 Sol, BEHAVIOR-1K 42.0% (GroundedRUA의 비교 대상) |
| 2026-12 | Thinker-RSI | [2612.18668](https://arxiv.org/abs/2612.18668) | S2 / S1 / S0 3계층, 하네스와 정책을 함께 개선 (UBTECH) |
| 2026-12 | Explicit Intelligence | [2612.26639](https://arxiv.org/abs/2612.26639) | 중첩 상태 차트로 컴파일, 실행 중 LLM 없음 |
| 2026-12 | ReSET (Smoke Before Fire) | [2612.24820](https://arxiv.org/abs/2612.24820) | VLA 실패 조기 감지 → 에이전트 개입 (학습된 감시자) |
| 2026-12 | SAGE-PhyRUA | [2612.43622](https://arxiv.org/abs/2612.43622) | 광학 실험 실물, 힘 제어 자기 개선 |
| 2026-12 | SchemaRUA | [2612.45878](https://arxiv.org/abs/2612.45878) | 보행 스킬 보관과 재사용 |
| 2026-12 | GrimoDex | [2612.28344](https://arxiv.org/abs/2612.28344) | 양손 12종, 실행 중 LLM 없음 |
| 2026-12 | GigaEvo-Robotics | [2612.02290](https://arxiv.org/abs/2612.02290) | 컨트롤러 진화, BEHAVIOR-1K 14개 태스크 |
| 2026-12 | HiPhys-RSI (2026 BEHAVIOR Challenge 우승) | [2612.35965](https://arxiv.org/abs/2612.35965) | 파이프라인과 VLA를 실행 시점에 선택 |
| 2026-12 | SHINE (Speak, Plan, Switch) | [2612.37610](https://arxiv.org/abs/2612.37610) | 말로 바뀌는 의도, 시간 색인 장면 메모리 + VLA |

## Context: 벤치마크, 서베이, 정책 내부 메모리

| 날짜 | 이름 | 출처 | 비고 |
|---|---|---|---|
| 2026-03 | RMBench + Mem-0 | [2603.01229](https://arxiv.org/abs/2603.01229) | 메모리 의존 양팔 9개 태스크 |
| 2026-05-11 | RoboMemArena | [2605.10921](https://arxiv.org/abs/2605.10921) | 26개 태스크, 평균 1,000 스텝 이상 |
| 2026-06 | EBench | [2606.18239](https://arxiv.org/abs/2606.18239) | 26개 태스크, ARX Lift 2 |
| 2026-06 | RoboMME-Interference | [2606.22338](https://arxiv.org/abs/2606.22338) | |
| 2026-07 | RoboDojo | [2607.04434](https://arxiv.org/abs/2607.04434) | Sim 42개 태스크, 5개 차원 |
| 2026-08 | XPolicyLab | [2608.09892](https://arxiv.org/abs/2608.09892) | RoboDojo 연관 |
| 2026-09 | MEMOBench | [2609.07047](https://arxiv.org/abs/2609.07047) | |
| 2026-09-29 | Systematically Exploring GPT-6 Astra as Embodied Policies (Galbot) | [2609.38537](https://arxiv.org/abs/2609.38537) | 평가. 정책 보조 vs 직접 제어 토큰 6.2억 vs 11.3억 (RoboDojo 50회씩). 30초 보행에 호출 250회 × 평균 39.9초 |
| 2026-10 | RobotWorld | [2610.10409](https://arxiv.org/abs/2610.10409) | |
| 2026-10 | SO-101 Bench | [2610.36420](https://arxiv.org/abs/2610.36420) | |
| 2026-10 | Mem4Act, RM-WAM | [2610.22323](https://arxiv.org/abs/2610.22323), [2610.15305](https://arxiv.org/abs/2610.15305) | 정책 내부 메모리 (범위 밖) |
| 2026-10-14 | Towards Agentic Robots (서베이) | [2610.20442](https://arxiv.org/abs/2610.20442) | 차별화 대상 |
| 2026-10-27 | Where the Harness Meets the Physical World (서베이) | [10.31224/8659](https://doi.org/10.31224/8659) | 우리 소스 9개 인용. 차별화 대상 |
| 2026-11 | RoboRisk / RoboHarm / ArmedAgent | LEASH, 2610.14043, 2611.11438 | 안전 평가 벤치마크 3종 (axis-safety 평가 설계 참고) |
| 2026-11 | HiddenPhys, RoboHD | ForceHarness, Tripwire | 힘 기반 / 사람 방해 벤치마크 |
| 2026-11-09 | Embodied First Exam (EFE) | [2611.12177](https://arxiv.org/abs/2611.12177) | 1,156개 태스크 / 47개 로봇, 8개 모델 + 런타임 조합. Astra + Codex 34% (Standard). 같은 모델의 런타임 교체로 최대 12p 차이. 우리 소스 8개 인용 |
| 2026-11-23 | SayDo | [2611.30957](https://arxiv.org/abs/2611.30957) | 안전. 6개 모델, 11,480회: 위험 행동률 채팅 14% → 시뮬 47% |
| 2026-12-02 | Robot Control Does Not Make Agents More Robust to Visual Attacks | [2612.03452](https://arxiv.org/abs/2612.03452) | 안전. 위조된 비상 정지 문구에 60%가 멈추고, 목적지를 카드에 맡기면 위험 카드를 90% 따름 → 감독 신호는 카메라로 위조할 수 없는 경로로 |
| 2026-12-04 | SHARD (Sequential Decomposition Attacks) | [2612.08233](https://arxiv.org/abs/2612.08233) | 안전. 해로운 목표를 나눠 지시하면 89–100% 성공. 상태를 기억하는 가드레일이 필요 |
| 2026-12-10 | The Vase Test | [2612.17223](https://arxiv.org/abs/2612.17223) | 안전 / verify. 물건을 깨뜨려도 49회 중 1회만 스스로 보고 (직접 물으면 50/50) |
| 2026-12-18 | Refusal Does Not Reliably Generalize When Models Are Embodied | [2612.31228](https://arxiv.org/abs/2612.31228) | 안전. 카메라 흐림만으로 거부율 75.0 → 11.6 |
| 2026-10-19 | Refuses When Asked, Complies When Acting | [2610.27350](https://arxiv.org/abs/2610.27350) | 안전. 첫 동작 전에 수행 여부를 묻는 검사 추가. 위험 지시 15/15 차단, 무해 지시 오탐 0/15 (소표본) |
| 2026-11-23 | RoboLiveMem | [2611.30047](https://arxiv.org/abs/2611.30047) | memory / 실시간. 34,176회: Claude와 GPT 8개 평균이 세계 정지 97% → 진행 50% |
| 2026-12-06 | RoboShadow | [2612.09980](https://arxiv.org/abs/2612.09980) | 추론 시간을 시뮬 시계에 반영. Astra 속도만 올려 20.1 → 31.5 |
| 2026-12-10 | What Does GPT-6-Astra Score When Nothing Is Tailored? | [2612.17522](https://arxiv.org/abs/2612.17522) | 같은 프롬프트로 14개 벤치마크. 참고값이 있는 12개 중 11개에서 하회 (RoboDojo 20.0 vs 68.9). 맞춤 없는 기준선 |
| 2026-12-15 | RUABench | [2612.25287](https://arxiv.org/abs/2612.25287) | 실시간 동적 조작 벤치마크 |
| 2026-12-22 | RUA-Arena | [2612.37516](https://arxiv.org/abs/2612.37516) | 연습 → 동결 → 전이 프로토콜, 하네스 7개 × 모델 3개. 우리 실험 공백 7의 평가 설계 참고 |
| 2026-12-24 | WEDex | [2612.40532](https://arxiv.org/abs/2612.40532) | 실물 양손. 완료 선언 오류 Opus 5.5 14/33, GPT-6.3 Astra 5% |
| 2026-11-29 | RoboAgentLab (서베이 + 플랫폼) | [2611.39431](https://arxiv.org/abs/2611.39431) | 우리 소스 19개 인용. **차별화 대상** |
| 2026-12-21 | Where Thought Meets the World: Anatomy of Embodied Agent Harnesses (서베이) | [2612.33998](https://arxiv.org/abs/2612.33998) | 우리 소스 11개 인용, 하네스 전용 서베이. **가장 가까운 차별화 대상** |
| 2026-11-29 | Self-Improving Embodied Agents / Agentic Robotics (서베이) | [2611.39809](https://arxiv.org/abs/2611.39809) | 2611.39572와 함께. 우리 소스 14개 / 5개 인용 |
| 2026-11-24 | ICLWorld | [2611.32649](https://arxiv.org/abs/2611.32649) | `abs`. 규칙을 맥락으로 배우는 능력. 로봇 쪽은 Opus 5.5 27%, Astra 26%. 규칙 질문은 98% 맞히고 수행은 20% |
| 2026-11-27 | RoboMite | [2611.37041](https://arxiv.org/abs/2611.37041) | `abs`. 앞 태스크 정보가 뒤 태스크에 필요한 17개 묶음. 구조화된 기록이 키프레임만보다 +4.9p |
| 2026-11-27 | How Much Has Embodied AI Progressed? (메타 분석) | [2611.37509](https://arxiv.org/abs/2611.37509) | `abs`. 정책 44개를 하나의 Elo 척도로. RoboDojo만 아직 포화되지 않음 |
| 2026-12-01 | Agentic AI for Long-Horizon Robotic Tasks (비교 연구) | [2612.01746](https://arxiv.org/abs/2612.01746) | `abs`. 프레임워크 21개. **성공 판정기의 정확도를 보고한 것은 1개뿐**, 실행기 / 스킬 / 모델을 고정하고 한 축만 바꾸는 프로토콜 제안. **차별화 대상** |
| 2026-12-02 | What Does the Success Rate Hide? | [2612.02930](https://arxiv.org/abs/2612.02930) | `abs`. 오픈 모델 21개 감사. 평가 파이프라인 버그 17개가 오류가 아닌 그럴듯한 점수로 나타남 |
| 2026-12-07 | e2RUA | [2612.10501](https://arxiv.org/abs/2612.10501) | `abs`. 태스크 중간에 질문을 섞어 이해와 실행의 격차를 측정 |
| 2026-12-08 | CaP-Safe | [2612.13899](https://arxiv.org/abs/2612.13899) | `abs`. 안전. 개발 중 / 배포 중 공격으로 안전 점수 −28 / −32% |
| 2026-12-09 | Robot Daily Exam | [2612.15352](https://arxiv.org/abs/2612.15352) | `abs`. memory. 10일 연속 근무 × 6개 직장. 날짜를 넘는 메모리 유무: GPT-6.2 Astra +2.7p, DeepSeek +13.2p (약한 모델에 더 큼). 사용자 시뮬레이터 판정은 완료를 과대평가 |
| 2026-12-12 | CurrentDojo | [2612.19531](https://arxiv.org/abs/2612.19531) | `abs`. 실물 18개 태스크 × 8개 모델, 1,000회 이상. 탁상에서는 비슷하고 휴머노이드에서 59점 차이 |
| 2026-12-16 | COOK-E | [2612.27404](https://arxiv.org/abs/2612.27404) | `abs`. 실시간 사람-로봇 협업. 평균적으로 사람 혼자보다 못함 (지연 포함 복합 원인) |
| 2026-12-17 | ARC-AGI-3D | [2612.28817](https://arxiv.org/abs/2612.28817) | `abs`. 추상 목표 48개 태스크. 긴급 상황 대응 4 / 240 |
| 2026-12-19 | Hidden Solver Dependencies | [2612.32182](https://arxiv.org/abs/2612.32182) | `abs`. 재현성. 코드가 같아도 **IK 솔버 설정만 바꾸면 82.8 → 47.5** → 솔버 설정도 하네스 버전에 고정해야 함 |
| 2026-12-21 | RoboNemesis | [2612.35259](https://arxiv.org/abs/2612.35259) | `abs`. 성공률 100% 프로그램이 깨지는 사례를 능동적으로 찾는 평가 |
| 2026-12-22 | RoamBench | [2612.36406](https://arxiv.org/abs/2612.36406) | `abs`. 장거리 이동 벤치마크. 공용 하네스로 7개 모델 |
| 2026-12-26 | Masonry Dojo | [2612.42551](https://arxiv.org/abs/2612.42551) | `abs`. 벽돌 5 mm 정밀도, Opus 5.6 20 / 20 |
| 2026-12-27 | REGAIN | [2612.43849](https://arxiv.org/abs/2612.43849) | `abs`. recovery. 같은 실패 상태에서 복구 시도. Astra도 750건 중 33.1%만 복구. 복구 정책 전환이 전체 성공을 낮출 수 있음 → 복구 축 평가 설계 참고 |
| 2026-12-28 | RoboNCAP | [2612.44596](https://arxiv.org/abs/2612.44596) | `abs`. 안전. 자동차 충돌 평가를 옮김. 거리 브레이크로 접촉은 0이 됐지만 **물체를 거친 간접 위험은 남음** (손이 노출된 채 버너 점화 23 / 30) → axis-safety |
| 2026-12-29 | When Must a Robot Plan Change? | [2612.45801](https://arxiv.org/abs/2612.45801) | `abs`. 안전. 명시적 안전 표와 결정론적 선택 규칙을 더해도 1차 위반 수는 그대로 (텍스트 연구, Luna / GPT-6.2 Sol) → axis-safety |
| 2026-11-23 | RoboInF | [2611.30555](https://arxiv.org/abs/2611.30555) | `abs`. 결과가 아니라 지시한 절차를 지켰는지 평가. GPT-6 Astra 포함 |
| 2026-11-23 | WorldLeague | [2611.30989](https://arxiv.org/abs/2611.30989) | `abs+`. 60개 태스크, 13개 시스템. 최고 Fable 5.2도 13 / 60. 하네스 ablation은 조건당 1회라 근거로 쓰지 않음 |
| 2026-11-24 | Does Research-Paper Context Improve… | [2611.32381](https://arxiv.org/abs/2611.32381) | `abs`. Opus 5에 논문을 문맥으로 주면 물리 시뮬에서 7 / 8 → 2 / 8. 표본이 작은 탐색 연구지만 **관련 지식을 더 넣는 것이 손해**인 사례 |
| 2026-11-27 | EmbodiedMonitor | [2611.37053](https://arxiv.org/abs/2611.37053) | `abs`. 자기 진행 상황 평가. 과대평가와 거짓 완료 보고가 흔함 → verify 축 평가 설계 참고 |
| 2026-11-28 | HUDDLE | [2611.39127](https://arxiv.org/abs/2611.39127) | `abs`. 여러 로봇이 증거를 나눠 갖는 결정. 구조화된 토의로 최대 +42p |
| 2026-11-30 | Access Control for Agentic AI (AGAC) | [2611.40914](https://arxiv.org/abs/2611.40914) | `abs`. 안전. 권한을 도구 목록이 아니라 허용된 결과 집합으로 정의하는 모델. 측정 없음 → axis-safety |
| 2026-11-30 | LBJ-Bench (Look Before You Jump In) | [2611.41406](https://arxiv.org/abs/2611.41406) | `abs`. 안전. VLM 12개 중 10개가 위험을 87% 넘게 알아보지만 조작 중 70% 넘게 거부하는 것은 2개 → axis-safety |
| 2026-11-30 | RoboBuilder | [2611.41336](https://arxiv.org/abs/2611.41336) | `abs`. 정밀 조립. Astra가 1 mm 기준 1.8% |
| 2026-12-01 | PersonaRobotBench | [2612.01475](https://arxiv.org/abs/2612.01475) | `abs`. 사용자 선호 추론과 실행을 나눠 평가 |
| 2026-12-02 | Beyond Static Policies (서베이) | [2612.03897](https://arxiv.org/abs/2612.03897) | `abs`. VLA의 배치 시점 기법 분류. 차별화 대상 |
| 2026-12-02 | Robots' Last Exam (파일럿) | [2612.04318](https://arxiv.org/abs/2612.04318) | `abs+`. 작업장 16개 전체 절차. 최고 Fable 5.2 5 / 16, 로봇 몸체로 실행하면 0. 단계별 성공이 전체 절차로 이어지지 않음 → long-horizon 평가 후보 |
| 2026-12-05 | DemoShift-Bench | [2612.08887](https://arxiv.org/abs/2612.08887) | `abs`. 사람 시연 영상 조건 변화. 에이전트형 VLM이 더 견고하지만 반복 / 충돌 회피 / 속도 지시에 약함 |
| 2026-12-06 | PhysicalHarm | [2612.10080](https://arxiv.org/abs/2612.10080) | `abs`. 안전. LLM이 유해 태스크의 59.0%를 시도, **짧은 확인 문구로 12.6%**, 목적을 숨기면 85.6%. 문구는 과잉 거부도 늘림 → axis-safety |
| 2026-12-09 | RoboExam | [2612.15228](https://arxiv.org/abs/2612.15228) | `abs`. VLM 에이전트, 월드 모델, 정책을 같은 태스크로 비교. 정답 미래를 줘도 실패한 계획을 거의 고치지 못함 |
| 2026-12-16 | Toy Challenge | [2612.26079](https://arxiv.org/abs/2612.26079) | `abs`. 장난감 107개. GPT-6.2 Astra가 지각 100 → 귀납 60.5. 추론량을 늘려도 정보 탐색은 거의 늘지 않음 |
| 2026-12-18 | DriveTutor | [2612.30158](https://arxiv.org/abs/2612.30158) | `abs`. 운전. Opus 5.5 완주율 15.8 → 65.3 (기본 하네스 대비). 조작이 아니라 맥락으로만 |
| 2026-12-18 | RDUA-Bench | [2612.30328](https://arxiv.org/abs/2612.30328) | `abs`. 모듈 로봇의 형태와 제어를 함께 설계하는 에이전트, 100개 태스크 |
| 2026-12-20 | Embodied Studio / RoboCha-40 | [2612.33569](https://arxiv.org/abs/2612.33569) | `abs+`. 에이전트가 태스크를 만들고 어렵게 변형. 최고 55.0%, 협업 30.0%. 비용 절반 이상이 실패 에피소드에서 나옴 |
| 2026-12-22 | Frontier Models are Strong Closed-Loop Drivers | [2612.37685](https://arxiv.org/abs/2612.37685) | `abs`. 운전. 프런티어 VLM이 전용 모델과 비슷하고 새 상황에 더 강함 |
| 2026-12-29 | EmbSocialBench | [2612.46056](https://arxiv.org/abs/2612.46056) | `abs`. 사람에게 반응해야 하는 상황의 32%만 적절. 말로 할 때보다 조작할 때 12p 낮음 |

## 후보 발굴용 리소스

- [awesome-frontier-models-as-robot-policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies)
- [Awesome-Agentic-Robots](https://github.com/chonghanqin/Awesome-Agentic-Robots)
- [trend-monitor](https://github.com/htkim27/trend-monitor): 소스 36곳을 매일 모으는 저장소. `survey-trend` 스킬이 읽는다
- [Awesome-Robot-Use-Agent](https://github.com/kairunwen/Awesome-Robot-Use-Agent): 아직 훑지 않음
