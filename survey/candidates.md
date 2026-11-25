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
- **2026-11-25 survey-watch**: 전체 검토 권장 11건 신규 (아래 표), 스크리닝 13건, Context 6건, 미검증 10건 추가. PyRUA-Lean은 미검증(리더보드 엔트리)에서 전체 검토 권장으로 이동

## Candidate: 전체 검토 권장 (survey-watch, `abs`–`abs+`)

core이면서 하네스 축에 측정된 근거가 있어 보이는 항목이다. 아직 스크리닝 수준(초록 + HTML 앞부분, 뒷부분은 도구 요약)이라 수치는 `survey-triage`의 본문 확인 전까지 인용하지 않는다. 우선순위 순.

| 우선 | 날짜 | 이름 | 출처 | 제어 모델 | 축 | 측정된 근거 / 메모 |
|---|---|---|---|---|---|---|
| 1 | 2026-11-23 | Embo-Harness | [2611.31201](https://arxiv.org/abs/2611.31201), [project](https://dravenalg.github.io/projects/Embo-Harness/) | GPT-6 Astra (xhigh) | action, exec, percep, subpolicy | **한 요소씩 바꾼 레시피 ablation** (RoboLab 20개 태스크): 절대 / 델타 EEF / 관절, 청크 4 / 8 / 15 / 30 (8이 최고), 시점 2개 vs 1개 65.0 vs 30.0, 해상도 224 → 640 65.0 → 83.3, 추론 강도, 명시적 계획(손해), VLA 정제 도구 90.0 → 96.7. 비동기 실행, 실패 리마인더는 기각. RoboLab-120 83.3 SR. 전체 시각 기록 유지 (자르면 KV 캐시 적중 95% → 25%). **주의**: 레시피를 같은 RoboLab 부분 집합에서 골랐고 표본 수 표기가 모순 (3회 vs 33회) |
| 2 | 2026-10-01 | PyRUA-Lean (Fewer Tokens, Better Action) | [2610.01939](https://arxiv.org/abs/2610.01939), [code](https://github.com/DAGroup-PKU/PyRUA-Lean) | GPT-6 Astra | action, cost | **같은 Astra와 같은 프리미티브로 Python 셀 vs 도구 호출**, 700개 인스턴스 (LIBERO-PRO, RoboTwin 2.0, RoboCasa365): 63.1 → 71.7, 둘 다 성공한 인스턴스에서 LLM 호출 −49%, 입력 토큰 −65%. RoboDojo SR 51.6 / 점수 58.2 (VLA, 특권 정보 없음). 4B 코더 GRPO 학습은 별도 (transfer). 행동 인터페이스 축의 A급 후보. JustRUA / AMP1(코드 SDK)와 대조 |
| 3 | 2026-11-10 | LEASH | [2611.14115](https://arxiv.org/abs/2611.14115), [project](https://zhuqinfeng1999.github.io/LEASH) | Astra, GPT-6.1 Sol, Luna, Gemini 4 Argon, Opus 5.5, Grok 4.7 | **safety** | 태스크 / 행동 / 커밋 3단 게이트 + 공유 안전 정책, 거부 시 플래너가 재계획. **같은 플래너 유무 비교**: 시뮬 RoboRisk-S 276회 / 조건, Astra 피해율 11.2 → 0.0, 안전 성공 79.0 → 80.8. 실물 13회 / 조건, 모든 모델 피해율 → 0 (Grok 제외). 게이트 모델이 "Jev"(버전 미기재). 시간과 비용 증가가 작다고 함 (수치 미확인). **axis-safety 1순위 근거** |
| 4 | 2026-10-31 | Auriga | [2611.01112](https://arxiv.org/abs/2611.01112), [code](https://github.com/lose4578/Auriga) | GPT-6 Astra (high) | verify, safety, percep, memory | 단일 진입 게이트(시뮬 정지 상태에서 궤적 미리 보기, 단계별 허용 오차, 이탈 시 정지 + 영수증), VGGT / SAM 3.1 3D 인지, 명시적 태스크 믿음 + 컨텍스트 밖 증거 기록. RoboDojo 6,300회 SR 57.7 / 점수 64.0 (같은 Astra 기준 하네스 22.5 / 29.0), RoboCasa365 73.2. 210회 진단: 특권 물체 이동 76.2 대비 격차의 68.3% 해소. **주의**: 하네스 13회 개발 반복을 같은 42개 태스크에서 측정 (공정성) |
| 5 | 2026-10-23 | LogLook | [2610.32348](https://arxiv.org/abs/2610.32348) | GPT-6 Astra | **memory**, cost | **같은 코드 / 프롬프트 / 예산에서 메모리만 교체**: 실행 근거 로그 + 변화 감지 프레임 vs 노트만. 모션 플래너 256회 92.6 vs 91.4 (유의하지 않음), 토큰 40.5k vs 71.3k (−43%), 이미지 46 vs 114. π0.5 실행기 128회 81.2 vs 81.2, 토큰 57.4k vs 118.6k. RoboMME 테스트 93.5. axis-memory의 M1(원본 로그) 근거 후보 |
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
| 2026-09-10 | 2AM | [노트](candidate-notes/2026-09-10_2am.md) | memory, subpolicy | transfer (Qwen 27B + 학습된 행동 모델). 메모리 ablation 없음. 엄격 성공률은 개선 없음. "메모리는 에이전트 쪽에" 아이디어는 Gamma와 EBench가 커버함 |
| 2026-09-29 | RoboHarness (Qu 외) | [노트](candidate-notes/2026-09-29_roboharness-qu.md) | percep, action | transfer (오픈 모델 Qwen). ablation 없음. 태스크별 사람 프롬프트라는 공정성 문제. percep 축은 K1, uni, AMP1, JustRUA가 같은 모델 대조로 커버함 |
| 2026-11-15 | A Matrix with Steps | [노트](candidate-notes/2026-11-15_matrix-with-steps.md) | verify, memory | LLM 로봇 루프 없음, 소규모 실험, 미출판 동반 논문에 의존. 검증 게이트 원칙은 Gamma(ablation)와 Reins가 커버함 |

## Candidate: 스크리닝 완료 (아카이브 기준 미달)

| 날짜 | 이름 | 출처 | 제어 모델 | 축 | 미달 사유 / 메모 |
|---|---|---|---|---|---|
| 2026-01-28 | FAEA | [2601.20334](https://arxiv.org/abs/2601.20334), [code](https://github.com/robiemusketeer/faea-sim) | Opus 4.5 (Agent SDK) | exec | 시뮬레이터 특권 상태(ground truth) 사용. Astra 이전 모델 |
| 2026-09 (v2 10-21) | HarnessPAI | [2609.29166](https://arxiv.org/abs/2609.29166) | 실행 중 LLM 없음 (π0.5 / WAM) | subpolicy, memory | transfer. 진화된 코드 하네스가 open-loop로 실행됨. 시드 중복 의심 |
| 2026-09 (코드 10-05) | HomeBody | [project](https://tml.stanford.edu/homebody/), [code](https://github.com/Stanford-TML/homebody) | GPT-6 Astra (기본), Claude Opus 5.5 (둘만 검증됨) | memory, action, safety | core 구조다. Unitree G1 휴머노이드가 Astra로 집을 탐색하고, Real2Sim 디지털 트윈과 공간 메모리를 만든 뒤 스킬(Navigate / Pick / Place / 서랍)로 long-horizon 가사를 한다. 하위 제어는 사전 학습 AMO. **논문이 없다** (arXiv 검색 0건, 2026-11-24). 성공률, 기준선, ablation이 없고 README에 "모델당 2회" 정도만 있다. 공개 코드와 논문 결과에 쓴 SuperOdometry 버전이 다르다. **논문이 나오면 재검토.** 실패 사유를 VLM에 돌려주는 스킬 계약, 기억 / 회상 스킬, 데드맨과 운영자 정지 요구는 memory / safety 축 참고 |
| 2026-09-09 | Show-Harness | [2609.10522](https://arxiv.org/abs/2609.10522) | Gemini 3.1 Pro (제로샷) / Qwen 2B FT | action, verify | 이산적인 시맨틱 행동 단위 + 플러그인 ablation이 있지만 Table 2와 ablation은 요약으로만 확인. 표본 20회. **재검토 후보**: JustRUA의 "시맨틱 연산은 손해"와 대비되는 결과 |
| 2026-09-17 | SafeHarness (Coding Agents with Harness for Safe Robot Control) | [2609.20822](https://arxiv.org/abs/2609.20822) | GPT-6 Astra (코딩 에이전트) | safety, action | `abs`만. 같은 에이전트 유무로 성공 81.2 vs 50.0, 충돌 회피 91.9 vs 34.4. 실행 중 가드가 아니라 계획 단계(장애물 바운딩 박스, 경로 후보, 사전 검증 후 재계획). 벤치마크와 표본 수 미확인. **axis-safety에서 본문 확인** |
| 2026-09-22 | Know Your Body (KnowBody) | [2609.28530](https://arxiv.org/abs/2609.28530) | 이름 없는 동결 VLM ("GPT6"는 미확인) | verify, memory | 모델명 미확인, 방법당 16회, 초기화와 혼재된 비교. 별도 증거 검토자, 바꿀 수 없는 안전 제약 S는 설계 참고용 |
| 2026-09-23 | RegenHarness | [2609.27612](https://arxiv.org/abs/2609.27612) | Qwen3-VL-Plus 등 | verify, safety, memory | 실험 없음 (프로토콜만 정의). 증거 게이트 커밋, 역할 분리 컨텍스트, 실패 시 닫히는 안전 거부는 **verify / safety 축 설계 참고** |
| 2026-09-24 | AdaHVLA | [2609.29204](https://arxiv.org/abs/2609.29204) | 런타임 Qwen3.7-Flash + VLA | subpolicy, verify | transfer. 하네스 코드를 LLM이 진화시키는 방식. 완료 확인과 복구 ablation 있음 (VLA 설정) |
| 2026-09-30 | Scale and Selection (하네스 진화) | [2609.39304](https://arxiv.org/abs/2609.39304) | GPT-5.6 Sol (Codex) + Xiaomi-Robotics-1 VLA 도구 | memory, verify | 하네스 자동 진화 연구 (연습 기반). 배치 크기와 Champion-Challenger 선택 ablation (LIBERO 51 → 67). 하네스 × 모델 2×2 (RoboCasa, 요약에서 옴). 진화 루프 설계는 SimplEvo / EmbodiedEvo와 비교 참고 |
| 2026-10-01 | OpenRUA | [2610.02459](https://arxiv.org/abs/2610.02459), [code](https://github.com/terminalworld/OpenRUA) | Opus 5 / GPT-6 Astra | action | core지만 하네스 요소 ablation 없음. 프리미티브 없이 ROS 2 터미널만 주는 "최소 인터페이스" 사례 (AMP1의 기본 하네스 결과와 같은 방향). **재검토 후보** |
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
| 2026-09 | Make Code as Policy Great Again | [2609.39018](https://arxiv.org/abs/2609.39018) | 프런티어 에이전트가 로봇 도구를 작성 / 진화. 우리 소스 3개 인용 |
| 2026-09 | Spotter | [2609.36808](https://arxiv.org/abs/2609.36808) | 임베디드 모델이 주도하고 VLM이 성찰 |
| 2026-10 | Embodied Playground | [2610.27039](https://arxiv.org/abs/2610.27039) | long-horizon 에이전트 로봇 벤치마크. 우리 소스 3개 인용 |
| 2026-11 | DiMuRe | [2611.04226](https://arxiv.org/abs/2611.04226) | 진단 기반 다층 복구 (recovery 축) |
| 2026-11 | InteractVLA | [2611.22584](https://arxiv.org/abs/2611.22584) | VLA를 에이전트의 대화형 도구로 (subpolicy 축) |
| 2026-11 | Alignment Drives Reuse | [2611.26376](https://arxiv.org/abs/2611.26376) | 이질적 경험에서 robot-use 에이전트 학습 |
| 2026-11 | Embodied-Harness (RSI) | [2611.27689](https://arxiv.org/abs/2611.27689) | 재귀적 자기 개선 하네스. Embo-Harness(2611.31201)와 다른 논문 |
| 2026-11 | EvoTER | [2611.27797](https://arxiv.org/abs/2611.27797) | 도구 사용 경험과 성찰로 진화 |
| 2026-11 | RoboWild | [기술 보고서 (HF)](https://huggingface.co/datasets/xlangai/RoboWild) | xlangai. Awesome-Agentic-Robots에만 등장 |
| 2026-11 | Gemini Hydrogen for Robotics + Antigravity 플러그인 | [code](https://github.com/google-deepmind/robotics-antigravity-plugin) | vendor (Google DeepMind). 기존 "Gemini 4 Argon for Robotics" 행과 관계 확인 필요 |
| ? | GO-3 Nano Preview, Q0-Preview | RoboDojo 리더보드 | 상위 엔트리, 출처 미확인 (리더보드는 JS 렌더링이라 2026-11-25 자동 조회 실패). PyRUA-Lean은 전체 검토 권장으로 이동 |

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

## 후보 발굴용 리소스

- [awesome-frontier-models-as-robot-policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies)
- [Awesome-Agentic-Robots](https://github.com/chonghanqin/Awesome-Agentic-Robots)
