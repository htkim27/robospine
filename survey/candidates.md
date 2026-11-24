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
| 2026-09 (코드 10-05) | HomeBody | [project](https://tml.stanford.edu/homebody/), [code](https://github.com/Stanford-TML/homebody) | GPT-6 Astra (기본), Claude Opus 5.5 (둘만 검증됨) | memory, action, safety | core 구조다. Unitree G1 휴머노이드가 Astra로 집을 탐색하고, Real2Sim 디지털 트윈과 공간 메모리를 만든 뒤 스킬(Navigate / Pick / Place / 서랍)로 long-horizon 가사를 한다. 하위 제어는 사전 학습 AMO. **논문이 없다** (arXiv 검색 0건, 2026-11-24). 성공률, 기준선, ablation이 없고 README에 "모델당 2회" 정도만 있다. 공개 코드와 논문 결과에 쓴 SuperOdometry 버전이 다르다. **논문이 나오면 재검토.** 실패 사유를 VLM에 돌려주는 스킬 계약, 기억 / 회상 스킬, 데드맨과 운영자 정지 요구는 memory / safety 축 참고 |
| 2026-09-09 | Show-Harness | [2609.10522](https://arxiv.org/abs/2609.10522) | Gemini 3.1 Pro (제로샷) / Qwen 2B FT | action, verify | 이산적인 시맨틱 행동 단위 + 플러그인 ablation이 있지만 Table 2와 ablation은 요약으로만 확인. 표본 20회. **재검토 후보**: JustRUA의 "시맨틱 연산은 손해"와 대비되는 결과 |
| 2026-09-22 | Know Your Body (KnowBody) | [2609.28530](https://arxiv.org/abs/2609.28530) | 이름 없는 동결 VLM ("GPT6"는 미확인) | verify, memory | 모델명 미확인, 방법당 16회, 초기화와 혼재된 비교. 별도 증거 검토자, 바꿀 수 없는 안전 제약 S는 설계 참고용 |
| 2026-09-23 | RegenHarness | [2609.27612](https://arxiv.org/abs/2609.27612) | Qwen3-VL-Plus 등 | verify, safety, memory | 실험 없음 (프로토콜만 정의). 증거 게이트 커밋, 역할 분리 컨텍스트, 실패 시 닫히는 안전 거부는 **verify / safety 축 설계 참고** |
| 2026-09-24 | AdaHVLA | [2609.29204](https://arxiv.org/abs/2609.29204) | 런타임 Qwen3.7-Flash + VLA | subpolicy, verify | transfer. 하네스 코드를 LLM이 진화시키는 방식. 완료 확인과 복구 ablation 있음 (VLA 설정) |
| 2026-09 (v2 10-21) | HarnessPAI | [2609.29166](https://arxiv.org/abs/2609.29166) | 실행 중 LLM 없음 (π0.5 / WAM) | subpolicy, memory | transfer. 진화된 코드 하네스가 open-loop로 실행됨. 시드 중복 의심 |
| 2026-10-01 | OpenRUA | [2610.02459](https://arxiv.org/abs/2610.02459), [code](https://github.com/terminalworld/OpenRUA) | Opus 5 / GPT-6 Astra | action | core지만 하네스 요소 ablation 없음. 프리미티브 없이 ROS 2 터미널만 주는 "최소 인터페이스" 사례 (AMP1의 기본 하네스 결과와 같은 방향). **재검토 후보** |
| 2026-10-05 | Inspect Robots | [2610.06306](https://arxiv.org/abs/2610.06306) | Astra, Sol, Opus 5.5 등 | safety, eval | 평가 프레임워크. 가드(클리핑, 이동 거리 상한)와 위험 지시 거부 미니 벤치마크. ablation 없고 수치는 그림에만 있음. **safety 축과 평가 인프라 참고** |
| 2026-10-08 | Embodied Turing Machines (COAP) | [2610.12369](https://arxiv.org/abs/2610.12369) | 테스트 때는 모델 없음 (오프라인에서 Opus 5.5가 코드 작성) | percep, verify | 실행 경로에 LLM이 없어서 core 정의 밖. RoboDojo SR 70.24, Long 56.4. 상태를 코드 변수로 두고 근거를 반환하는 프리미티브는 참고용 |
| 2026-10-28 | Unitree RobotSkills | [code](https://github.com/unitreerobotics/unitree_robotskills) | GPT-6 Astra (내비게이션 기본), Qwen3-VL, DeepSeek 등 | action, concur, safety | vendor (Unitree 공식 org). `SKILL.md` 기반 스킬 묶음(그림, 오목, 장기, 내비게이션, 마커 정리)으로 G1-D / R1-D / R1-7a에 연결한다. 논문과 정량 평가가 없다 (추론 20–30초 / 스텝 정도만 기재). 장기 수는 Fairy-Stockfish가 둔다. **safety 축 설계 참고**: 그리퍼 해제 전 사람의 명시적 확인(모델이 스스로 승인 생성 금지), LiDAR 반사 정지(0.45 m)와 감속 구역, 이동 거리 / 속도 상한, 모델 침묵 8초 후 정지 워치독, 재시도 횟수 제한. **concur 참고**: 움직이는 동안 추론 (명령 스트림 병합) |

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
| ? | GO-3 Nano Preview, PyRUA-Lean, Q0-Preview | RoboDojo 리더보드 | 상위 엔트리, 출처 미확인 |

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
| 2026-10 | RobotWorld | [2610.10409](https://arxiv.org/abs/2610.10409) | |
| 2026-10-14 | Towards Agentic Robots (서베이) | [2610.20442](https://arxiv.org/abs/2610.20442) | 차별화 대상 |
| 2026-10 | SO-101 Bench | [2610.36420](https://arxiv.org/abs/2610.36420) | |
| 2026-10 | Mem4Act, RM-WAM | [2610.22323](https://arxiv.org/abs/2610.22323), [2610.15305](https://arxiv.org/abs/2610.15305) | 정책 내부 메모리 (범위 밖) |

## 후보 발굴용 리소스

- [awesome-frontier-models-as-robot-policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies)
- [Awesome-Agentic-Robots](https://github.com/chonghanqin/Awesome-Agentic-Robots)
