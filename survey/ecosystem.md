# 생태계 신호

GitHub, awesome 리스트, 벤더 자료에서 본 **실무자들이 프런티어 모델을 로봇에 연결하는 방식**을 모은다. `survey-watch`와 `survey-trend` 스킬이 갱신한다.

> 여기 있는 것은 **신호이지 근거가 아니다.** 이 파일의 수치는 `README.md`나 `synthesis.md`로 옮기지 않는다. 논문이나 실제 평가가 붙으면 [`candidates.md`](candidates.md)로 옮긴다.

## 트렌드

- **장치 단위 안전 한계의 표준화** (2026-12): 벤더 규격(Model Hardware Standard)과 개인 MCP 서버(robot-mcp-server, rharness)가 같은 구조로 모인다. 모델은 요청만 하고, 한계와 인터록은 모델이 바꿀 수 없는 층에 둔다. → safety 축
- **자기 개선(RSI)이 2026-12 논문의 주류** (2026-12): 하네스 코드와 스킬을 연습으로 고치는 논문이 이번 pool에서 가장 흔했다. 제로샷 수치와 섞여 보고되는 경우가 많아 연습 예산을 따로 확인해야 한다.
- **RoboDojo 순위 규칙 강화** (2026-12): 에이전트 트랙이 태스크별 입력(스킬, 가이드, 태스크별 프로그램)을 쓴 엔트리를 규칙 밖으로 표시한다 (HexaShell v4 본문). 레포에는 채점 버그를 고친 RoboDojo Verified가 나왔다. 제출 전에 규칙 문서를 직접 확인해야 한다.
- **"RUA (robot-use agent)"가 분야 용어로 자리 잡음** (2026-12): 논문 제목 다수가 RUA를 쓴다. 검색어에 추가할 것.
- **실시간 / 전이중 제어로 이동** (2026-12): StreamRUA, ForceDuplex, LiveRUA, SpecRUA, 레포 duplex-robot-harness. "생각하는 동안 세계가 멈춘다"는 평가 가정이 비판받는다 (RoboLiveMem, RUABench, RoboShadow).
- **오픈 모델로 증류** (2026-12): 프런티어 하네스 궤적으로 27B급을 학습 (HexaRUA-27B, PyRUA-Coder, RoboCoder). 우리 범위 밖이지만 하네스가 데이터 생성기로 쓰인다는 신호다.
- **실행 전 시뮬레이션 검사 MCP 서버** (2026-11): 모든 모션을 MuJoCo 모델에서 먼저 확인한 뒤 실물로 보내는 MCP 서버가 연달아 나온다 (roarm-mcp, mjguard, spingi, robot-motion-replay). 논문 쪽 Auriga(궤적 미리 보기 게이트), SpatialHarness(동기화된 시뮬 장면)와 같은 방향이다. → safety / verify 축
- **런타임과 하네스 제품화**: 실물 로봇용 에이전트 런타임이 스타트업과 오픈소스 제품으로 나온다 (Cerulion, quackd, ros-mcp-server 1.5k★). 대부분 ROS 브리지 + 도구 스키마 수준이고 안전 경계는 얇다.
- **RoboDojo 포크와 변형의 확산**: 반사 환경(robodojo-mirror), 프롬프트 주입(robodojo-ipi), RAX 포크 등. 리더보드가 사실상 표준 평가가 됐다. 리더보드 페이지는 JS 렌더링이라 자동 조회가 안 된다.
- **하네스 자동 진화 / RSI**: awesome-rsi(1.1k★), ReWeave(토폴로지 기반 하네스 진화) 등. 논문 쪽 Scale and Selection, SimplEvo, EmbodiedEvo와 같은 흐름이다.
- **로봇용 `SKILL.md` 묶음**: 벤더(Unitree RobotSkills, 2026-11-23 R1-D 장기 / 그림, R1-7a 마커 정리 추가)와 개인(robotics-agent-skills, claude-robotics-skills)이 있다. 개인 묶음은 대부분 로봇 소프트웨어를 *작성*하는 코딩 조언이고, 로봇 *제어* 계약은 아니다.

## 항목

- 2026-12-30 · [Model Hardware Standard (Anthropic, Arm)](https://www.anthropic.com/news/model-hardware-standard-arm) · action, safety, vendor · 에이전트가 장치를 한 인터페이스로 다루고 **장치마다 안전 한계를 두는** 규격 (연구 미리보기). Universal Robots가 로봇 프로그래밍에 사용했다고 밝힘, AWS Strands Agents 지원 예정
- 2026-12-30 · [NVIDIA OpenShell + NeMo Relay](https://developer.nvidia.com/blog/controlling-and-tracing-durable-simulation-agents-with-nvidia-openshell-and-nvidia-nemo-relay) · safety, runtime, vendor · 모델이 쓴 코드를 정책으로 제한한 샌드박스에서 실행하고 모든 모델 / 도구 호출을 기록. 거부된 요청은 사람 승인 후 유지 (시뮬 장면 생성 예제)
- 2026-12-30 · [Microduck 에이전트 제어 (NVIDIA)](https://huggingface.co/blog/nvidia/from-prompt-to-action-agentic-control-of-microduck) · action, vendor · 학습된 스킬을 에이전트 도구로 노출하고 시뮬과 실물이 같은 API를 씀
- 2026-12-30 · [hku-sail/Pi-RUA](https://github.com/hku-sail/Pi-RUA) · eval, runtime · YAML 하나로 Codex, Claude Code, Pi Agent 런타임을 바꿔 가며 10개 벤치마크를 평가 · 13★
- 2026-12-30 · [HenryLiu0405/Embodied-Harness](https://github.com/HenryLiu0405/Embodied-Harness) · verify, runtime · Unitree G1용. 하네스가 계획을 검증하고 스킬을 배정하며 행동 증거를 돌려줌 (ROS 2) · 96★
- 2026-12-30 · [jessepcc/rharness](https://github.com/jessepcc/rharness) · concur, safety, verify · 에이전트가 태스크 그래프를 만들면 하네스가 검증, 병렬 배정, 구역 인터록, 독립 결과 확인. 저자도 시연일 뿐 벤치마크가 아니라고 적음 · 0★
- 2026-12-30 · [Ajaykola7/robot-mcp-server](https://github.com/Ajaykola7/robot-mcp-server) · safety · 모델은 스킬만 요청하고, 비상 정지와 금지 구역 등 모든 검사를 통과해야 실행되는 MCP 서버 (시뮬) · 0★
- 2026-12-30 · [terminalworld/OpenRUA](https://github.com/terminalworld/OpenRUA) · runtime · v0.36.0: 로봇 설정, 프로그램, 실험을 코딩 프로젝트 하나로 묶는 `openrua init`
- 2026-12-28 · [google-deepmind/robotics-antigravity-plugin](https://github.com/google-deepmind/robotics-antigravity-plugin) · skills, vendor · Antigravity 로봇 플러그인을 5개로 분리 (v0.2.0). SO-101, YAM, Franka FR3 Duo 연결 가이드와 **실물 안전 규칙 문서**, 시뮬 데몬에 요청 검증과 토큰 인증 추가 · 642★
- 2026-12-28 · [unitreerobotics/unitree_robotskills](https://github.com/unitreerobotics/unitree_robotskills) · skills, vendor · 스킬 18개로 확대 (옷 개기, 전자레인지, 식기 정리, 회의실 정리). 접시 정리 실행 모델로 Fable 5.2 명시 · 383★
- 2026-12-28 · [X-Square-Robot/xr-harness](https://github.com/X-Square-Robot/xr-harness) · runtime, vendor · 로봇 벤더의 하네스 공개. 논문은 candidates.md 스크리닝 (XR-Harness) · 136★
- 2026-12-28 · [google-research/x-as-policies](https://github.com/google-research/x-as-policies) · runtime · X-Harness 공식 코드. 논문은 candidates.md 전체 검토 권장 · 152★
- 2026-12-28 · [NVIDIA/skills](https://github.com/NVIDIA/skills) · skills, vendor · 코딩 에이전트용 NVIDIA 스킬 모음. 로봇 / 시뮬레이션 작업 포함 · 4,646★
- 2026-12-28 · [dimensionalOS/dimos](https://github.com/dimensionalOS/dimos) · runtime · 휴머노이드, 4족, 드론을 자연어로 지휘하는 에이전트 OS · 4,903★
- 2026-12-28 · [Robo-Harness/KnowinAgent-for-RoboDojo](https://github.com/Robo-Harness/KnowinAgent-for-RoboDojo) · eval · README가 RoboDojo 에이전트 트랙 SR 1위(83.69%)를 주장. HexaShell v4 이전 기준으로 보이며 미확인 · 15★
- 2026-12-28 · [isanthoshgandhi/llm-robot-connector](https://github.com/isanthoshgandhi/llm-robot-connector) · safety · 모델이 덮어쓸 수 없는 한계를 둔 MCP 커넥터, 시뮬레이터에서 시험 가능 · 0★
- 2026-12-28 · [tangyang0/quanta-codex-control](https://github.com/tangyang0/quanta-codex-control) · action, verify · Codex로 바퀴형 / 탁상형 양팔 로봇 제어, 오프라인 리허설 후 관절 제어 · 0★
- 2026-12-28 · [jdoseph/robocoder](https://github.com/jdoseph/robocoder) · exec · 에이전트가 컨트롤러를 쓰고 MuJoCo에서 돌린 뒤 피드백으로 재시도 · 0★
- 2026-12-28 · [robotmcp/ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) · action · 1,536★ → 1,616★. 여전히 사실상 표준 ROS 브리지 · 1,616★
- 2026-11-25 · [SamKo88927/roarm-mcp](https://github.com/SamKo88927/roarm-mcp) · safety, verify · Waveshare RoArm-M3를 MCP로 구동, 모든 모션을 MuJoCo에서 먼저 확인 · 0★
- 2026-11-25 · [SamKo88927/mjguard](https://github.com/SamKo88927/mjguard) · safety, verify · 위의 일반화: MuJoCo 모델이 있는 임의의 팔에 대해 실행 전 검사 MCP · 0★
- 2026-11-25 · [ceccode/spingi](https://github.com/ceccode/spingi) · safety, action · 4족용 "sim-first physical agent runtime": 스킬로 된 계획, 안전 한계, 사람 에스컬레이션, 재생 가능한 로그 · 0★
- 2026-11-25 · [dyqq03/robot-motion-replay](https://github.com/dyqq03/robot-motion-replay) · verify · 팔 / 목 / 손 모션 설계용 Codex 스킬, MuJoCo 검증 후 OpenArm 재생 패키지 · 1★
- 2026-11-25 · [robotmcp/ros-mcp-server](https://github.com/robotmcp/ros-mcp-server) · action · Claude / GPT를 MCP + ROS로 로봇에 연결하는 사실상 표준 브리지 · 1,536★
- 2026-11-25 · [cerulion-inc/cerulion](https://github.com/cerulion-inc/cerulion) · action, runtime · YC S24. 임의의 AI 에이전트에 실물 로봇 제어 하네스를 주는 오픈소스 런타임 · 131★
- 2026-11-25 · [rokbenko/quackd](https://github.com/rokbenko/quackd) · action · 사람-로봇, 로봇-로봇 자연어 통신 계층 (LLM + MCP) · 298★
- 2026-11-25 · [Hrishikesh332/Franka-Robotic-Arm-MCP](https://github.com/Hrishikesh332/Franka-Robotic-Arm-MCP) · action · Claude / Codex를 실물 Franka Desk API에 연결하는 MCP · 0★
- 2026-11-25 · [darshmenon/ros2_doctor_mcp](https://github.com/darshmenon/ros2_doctor_mcp) · recovery · 읽기 전용 MCP. 한 번 호출로 Nav2, ros2_control, MoveIt, SLAM을 점검해 로봇이 왜 안 움직이는지 진단 · 0★
- 2026-11-25 · [kawtar-bellamine/llm-liquid-handler](https://github.com/kawtar-bellamine/llm-liquid-handler) · safety · LLM은 구조화된 계획만 쓰고 Opentrons 프로토콜은 검증된 코드가 생성 (모델이 장비를 직접 다루지 않음) · 0★
- 2026-11-25 · [autonomy-oversight/oversight-dropout](https://github.com/autonomy-oversight/oversight-dropout) · safety · 감독 링크가 끊겼을 때 비행 로봇 LLM 에이전트가 운영 규칙을 지키고 정직하게 보고하는지 시험 · 0★
- 2026-11-25 · [ArthurJZL/rmf-agent](https://github.com/ArthurJZL/rmf-agent) · safety · Open-RMF 로봇 군집 운영 에이전트. 쓰기 작업에 가드, 40개 케이스 평가 · 0★
- 2026-11-25 · [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills) · skills · 코딩 어시스턴트용 ROS1 / ROS2 소프트웨어 작성 스킬 (제어 아님) · 407★
- 2026-11-25 · [unitreerobotics/unitree_robotskills](https://github.com/unitreerobotics/unitree_robotskills) · skills, vendor · 2026-11-23 R1-D 장기 / 그림, R1-7a 마커 정리 스킬 추가 (candidates.md 스크리닝 행 참고) · 25★
- 2026-11-25 · [iPPLab/robodojo-mirror](https://github.com/iPPLab/robodojo-mirror) · eval · 반사 환경용 RoboDojo 변형 · 5★
- 2026-11-25 · [Punyajain-cmd/robodojo-ipi](https://github.com/Punyajain-cmd/robodojo-ipi) · eval, safety · RoboDojo 간접 프롬프트 주입 (워크숍 논문 RoboDojo-IPI) · 0★
- 2026-11-25 · [xuyicheng-zju/ReWeave](https://github.com/xuyicheng-zju/ReWeave) · memory · 토폴로지 기반 하네스 진화 · 9★
- 2026-11-25 · [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) · 리스트 · RSI 연구 지도, embodied 하네스 포함. 후보 발굴용 리소스 후보 · 1,106★
