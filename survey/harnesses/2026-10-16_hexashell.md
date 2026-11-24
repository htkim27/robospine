# HexaShell

| 항목 | 내용 |
|---|---|
| 제목 | HexaShell: A Universal Harness for Robot Coding Agents in Simulation and the Real World |
| 저자 / 기관 | Hongcheng Gao, Jianshu Zeng, Alex Zhou 외 16명 (교신: Xiao He) / hexafuture.ai |
| 날짜 | v1: 2026-10-16, v3: 2026-11-03 |
| 링크 | arXiv: [2610.23479](https://arxiv.org/abs/2610.23479) / 코드: [HexaFuture/HexaShell](https://github.com/HexaFuture/HexaShell) |
| 구분 | harness |
| Tier / 축 | **core** (GPT-6 Astra xhigh, 실물은 GPT-6.1 Terra + Astra 판정) / exec, percep, memory(스킬), safety |
| 검증 상태 | **full*** (v3 본문 §1–6과 부록 A–H 대부분을 원문으로 읽음. 부록 I–K(실패 분류, 비용 상세, 실물 상세)는 미확인) |

## 한 줄 요약

코딩 에이전트가 **샌드박스로 격리된 영속 Python 워커**에서 셀을 실행한다. 도구는 14개(모션 4, 인지 5, 상태 5)이고, 기하 계산은 SAM 3와 NumPy/OpenCV가 맡는다. 태스크별 Markdown 스킬을 붙이면 RoboDojo SR이 85.0%가 된다.

## 아키텍처 (원문 확인)

- **모델 도구는 두 개뿐**: `python(code)`, `finish(status, summary)`. 턴당 셀 하나가 기본이고, 한 응답에 여러 셀을 넣으면 순서대로 실행한다.
- **하네스 도구 14개**
  - 모션: goto, gripper, home, wait
  - 인지: look, find, measure, to_world, to_pixel
  - 상태: task, state(), things, image, camera
- 추론하는 동안 시뮬레이터는 멈춘다. 실제 움직임만 스텝 예산을 쓴다.
- **인지**: SAM 3, 외곽선으로 visual hull 구성, minAreaRect, 깊이 역투영(LIBERO-PRO, RoboCasa). 측정값에 오차 추정(`.err_mm`)이 붙고, 두 시점 차이가 약 5 mm를 넘으면 경고한다. **VLM은 거리를 직접 추정하지 않는다.**
- **안전**
  - 샌드박스: Landlock + seccomp, TCP 차단, import 허용 목록
  - `dry_run`: 움직이지 않고 도달 가능성과 비용 확인
  - 정체나 파지 손실 시 셀의 나머지 실행을 중단
  - 에피소드 한도: RoboDojo 응답 100회 / 90분, 그 외 40회 / 2시간
  - 실물: URAI가 매 모션을 계획하고 충돌을 검사한 뒤 실행
- **컨텍스트**: 이미지 창만 관리한다. 시작 이미지는 항상 남기고, 나머지가 20장 또는 8 MB를 넘으면 가장 오래된 것부터 자리표시자로 바꿔 14장으로 줄인다. 텍스트 히스토리 정책은 읽은 범위에 없다.
- **스킬** (§2.4, E.6)
  - Markdown 5개 섹션: 판정 기준 / 흐름 / 검증된 파라미터 / 흔한 실패와 해결 / 전형적 스텝 비용
  - **분석 에이전트가 이전 실행 기록으로 초안을 쓰고, 사람이 모든 초안을 검토**한다. 검사 스크립트가 규칙을 강제한다.
  - 205개 중 코드가 들어간 건 3개뿐이다.

## 핵심 결과 (원문 확인)

| 비교 | 수치 | 출처 |
|---|---|---|
| **같은 Astra, 다른 하네스** (RoboDojo) | RoboDojo 팀 에이전트 SR 22.48 / 점수 28.97 → **HexaShell(스킬 없음) SR 69.92 / 점수 75.73** | Table 3 |
| 스킬 추가 | SR **85.00** / 점수 88.81 (1,260건 중 857 → 1,054 성공) | Table 3, A.2 |
| 차원별 SR (스킬 없음 → 있음) | Gen 64.44 → 77.78 / Prec 52.50 → 86.25 / **LH 54.58 → 82.92** / Mem 98.89 / Open 79.17 (Open에는 스킬 없음) | Table 3, 6 |
| 스킬 짝 비교 | RoboDojo 1,020건에서 스킬 있을 때만 성공 234 vs 없을 때만 37 (부호 검정 p<0.001). RoboCasa 1,500건 +466 / −72. LIBERO-PRO 540건 252 → 531 | Table 14 |
| long-horizon 태스크별 | make kong 0 → 30, fasten screws 10 → 30, plug in charger 9 → 28, pack into box 8 → 26, build tower 14 → 29 | §3.4, Table 10 |
| 범용 도구 vs 태스크 전용 코드 | HexaShell-TaskTools(태스크 전용, 공식 평가) SR 46.85 vs 범용 69.92 (루프, 인지 등도 함께 다름) | Table 3 |
| 다른 벤치마크 (스킬 있음 / 없음) | RoboCasa365 85.6 / 59.3 (없음 쪽은 이미지 50장) · LIBERO-PRO 96.7 / 78.3 (시드 다름, 짝 비교 아님) · RoboTwin 96.8 / 82.2 (시드와 지시문 다름) | Table 4, 8, 9 |
| 스킬로 줄어든 비용 | 턴 −17%, 스텝 −19%, **추론 토큰 −44%**. measure 호출 중앙값 16 → 11. xhigh는 high보다 턴당 추론 토큰 2.4–3.3배 | §3.4, §3.2, App. D |
| 미끄러짐 | 스킬 있을 때 1,020건 중 153건에서 미끄러짐. 이 중 46%만 성공 (나머지는 91% 성공) | §3.5 |
| 실물 (양팔 PiPER-X 3대) | 76/90 (shuffle 10, sort 10, stack 9, unstack 8, cover 10, pens 7, papaya in 9, papaya out 5, PushT 8) | Table 5 |

## 축 관점

- **하네스만으로 같은 Astra의 RoboDojo SR이 22.48에서 69.92로 3배가 된다.** 기하를 코드로 계산하고, 셀 단위로 실행하고, 실패 시 중단하는 구조가 핵심이다.
- **memory(M5 스킬)**: 서술형 스킬(코드는 1.5%뿐)이 LH를 54.58에서 82.92로 올리고 추론 토큰을 44% 줄였다. 태스크별로 쓰고 사람이 검토하는 **연습 기반 플러그인**이다.
- **safety**: Code Mode에서 쓸 수 있는 구체적인 안전 경계 설계(샌드박스, dry-run, 중단 조건, 한도)를 제공한다.
- **실패**: 쥔 물체 미끄러짐이 주요 병목이다. 파지 유지와 확인이 다음 개선 대상이다.
- 주의
  - 모든 수치는 공개 테스트 레이아웃(시드 0–2, 태스크당 30)에서 저자가 직접 돌린 결과다. 공식 리더보드(숨긴 레이아웃, 50 에피소드)와 다르다. HexaShell은 공식 평가에 제출됐지만 점수는 아직 없다.
  - SAM 3와 기하 부분은 ablation하지 않았다.
