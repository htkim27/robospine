# 생태계 신호

GitHub, awesome 리스트, 벤더 자료에서 본 **실무자들이 프런티어 모델을 로봇에 연결하는 방식**을 모은다. `survey-watch` 스킬이 갱신한다.

> 여기 있는 것은 **신호이지 근거가 아니다.** 이 파일의 수치는 `README.md`나 `synthesis.md`로 옮기지 않는다. 논문이나 실제 평가가 붙으면 [`candidates.md`](candidates.md)로 옮긴다.

## 트렌드

- **실행 전 시뮬레이션 검사 MCP 서버** (2026-11): 모든 모션을 MuJoCo 모델에서 먼저 확인한 뒤 실물로 보내는 MCP 서버가 연달아 나온다 (roarm-mcp, mjguard, spingi, robot-motion-replay). 논문 쪽 Auriga(궤적 미리 보기 게이트), SpatialHarness(동기화된 시뮬 장면)와 같은 방향이다. → safety / verify 축
- **런타임과 하네스 제품화**: 실물 로봇용 에이전트 런타임이 스타트업과 오픈소스 제품으로 나온다 (Cerulion, quackd, ros-mcp-server 1.5k★). 대부분 ROS 브리지 + 도구 스키마 수준이고 안전 경계는 얇다.
- **RoboDojo 포크와 변형의 확산**: 반사 환경(robodojo-mirror), 프롬프트 주입(robodojo-ipi), RAX 포크 등. 리더보드가 사실상 표준 평가가 됐다. 리더보드 페이지는 JS 렌더링이라 자동 조회가 안 된다.
- **하네스 자동 진화 / RSI**: awesome-rsi(1.1k★), ReWeave(토폴로지 기반 하네스 진화) 등. 논문 쪽 Scale and Selection, SimplEvo, EmbodiedEvo와 같은 흐름이다.
- **로봇용 `SKILL.md` 묶음**: 벤더(Unitree RobotSkills, 2026-11-23 R1-D 장기 / 그림, R1-7a 마커 정리 추가)와 개인(robotics-agent-skills, claude-robotics-skills)이 있다. 개인 묶음은 대부분 로봇 소프트웨어를 *작성*하는 코딩 조언이고, 로봇 *제어* 계약은 아니다.

## 항목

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
