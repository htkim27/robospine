# HANDOFF — 다음 세션 인계

> 마지막 갱신: 2026-12-30 (survey-watch + survey-trend)
> 다음 세션은 이 문서와 `CLAUDE.md`를 먼저 읽고 시작한다.
> 이 문서는 **서베이**의 인계만 다룬다. 시뮬레이션 실험의 현재 상태는 [`experiments/TODO.md`](experiments/TODO.md)에 있다.

## 1. 지금 어디까지 왔나

**현재 단계**: 로드맵 1단계 "Survey & Archive" ([README.md](README.md#roadmap)). 아카이브의 골격과 핵심 인사이트 정리는 끝났고, 남은 일은 보강과 재검토다.

| 산출물 | 상태 |
|---|---|
| `survey/harnesses/` | 아카이브 **23개** (core 21, transfer 2. 2026-11-25 Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook 추가). 파일명 `YYYY-MM-DD_<name>.md` (v1 제출일). **2026-11-25 전부 새 형식으로 재작성** (TL;DR → 하네스 카드 → 등급 붙은 설계 결정 → Mermaid 흐름 → 성과 → 가져갈 것 → 주의 → 부록) |
| `survey/candidate-notes/` | 격하된 4개의 노트 (RoboHarness Huang / Qu, 2AM, Matrix with Steps) |
| `survey/candidates.md` | **아카이브 판단 기준** + 격하 / 스크리닝 / 미검증 후보와 사유 |
| `survey/synthesis.md` | 축별 패턴 9개, RoboDojo 현황표(같은 Astra 기준), 코어 / 플러그인 잠정 표, 실험 공백 7개 |
| `survey/axis-memory.md` | 메모리 축 설계. M0–M2는 코어, M3–M5는 플러그인 |
| `survey/design-notes.md` | 근거는 아니지만 설계에 쓸 메커니즘 (축별, 2026-11-25 생성) |
| `survey/ecosystem.md`, `survey/watch-log.md` | 생태계 신호, `survey-watch` / `survey-trend` 실행 기록 (2026-11-25 생성) |
| `README.md` | Survey Archive 표(Axes 열 포함), Key insights 7개, Open gaps |
| `.claude/skills/` | `survey-watch`(갱신·발굴), **`survey-trend`(두 번째 검색 pool, `~/dev/trend-monitor`와 같은 방식. 서베이 갱신 때 둘 다 실행)**, `survey-triage`(격상 판단), **`survey-write`(하네스 파일 작성 형식과 톤)** |

**검증 상태**
- `full`: ASPIRE, VIA, BATON, K1 (v2), Gamma, MeMoREval, RoboMME, EmbodiedEvo, EBench, RAX, SimplEvo, JustRUA, Reins, PyRUA-Lean, LogLook, Auriga, LEASH, Embo-Harness
- `full*` (일부 미확인): RoboProbe L3 (논문 §4 이후 요약), Astranomy (논문 미공개, 프로젝트 페이지 끝 잘림), HexaShell (v4는 §4–5와 부록 일부만. I.1–I.3, J, L 미확인), uni-robot-agent (부록 요약만), AMP1 (v4 원문 전체 확인, 그림에만 있는 값과 프롬프트 소스 미확인)

## 2. 꼭 지킬 것 (CLAUDE.md 요약)

- 목적: 공개된 하네스를 근거로 **가장 안정적이고 효과적이며 확장 가능한 long-horizon 하네스**를 만든다. 타깃은 **프런티어 API 모델이 학습 없이 로봇을 쓰는 것**이다.
- 아카이브 기준: `core`(프런티어 모델이 상위 제어자, 학습 없음)이면서 **측정된 축 근거**가 있어야 한다. transfer는 다른 곳에 없는 ablation이 있을 때만 받는다.
- 수치는 1차 출처 원문으로만 확인한다. README 전용 수치나 요약에서 읽은 수치는 표시를 붙인다.
- 커밋과 PR에 Claude attribution 줄을 넣지 않는다.

## 3. 지금까지의 핵심 결론 (한 줄씩)

1. 같은 모델에서 **하네스가 상한을 정한다** (Astra RoboDojo 공식 SR 22.5 → 57.7 Auriga, 에이전트 트랙 34개 태스크 20.4 → 74.0 HexaShell v4, 점수 29.0 → 51.9 uni).
2. **하네스의 두께는 모델 강도에 맞춰야 한다**: 보조 도구는 강한 모델에 손해, 약한 모델에 이득 (AMP1, VIA). → 보조 도구는 모델 등급별 플러그인
3. long-horizon의 1차 병목은 **결정 예산 × 지연 시간**이다 (추론이 실행 시간의 97%).
4. 절대 EEF, 짧은 모션, **기하는 LLM 바깥 코드**로 계산 (카메라 파라미터만으로 31 → 55, 픽셀 → 3D 호출을 빼면 67.8 → 41.8 HexaShell v4).
5. 실패는 **전환 지점과 확인 안 된 done**에 몰린다 → 결정론적 검증 게이트
6. 메모리: 코어는 원본 로그 + 텍스트 전체 / 이미지 제한 + 검증된 태스크 상태. 연습 기반 메모리는 가장 큰 레버지만 태스크별이다.
7. 비용과 지연 시간은 1급 지표다.

## 4. 다음 할 일 (우선순위 순)

**A′. (2026-12-30 신규) 전체 검토 권장 14건** (`survey/candidates.md` 첫 표). 아래 A와 함께 `survey-triage`로 처리하고, 같은 질문끼리 묶어 읽는다:
   - **두께 × 모델 등급** (공백 3): **ORA** (2612.45193)를 Robo-Pi, X-Harness와 함께. **3DWorld-Nav** (2612.05553)는 강한 모델이 이득, Qwen3.8-27B가 손해라 결론 2번과 방향이 반대다. 2612.44553(파지 검출기 유무)도 같은 질문
   - **인터페이스 단계별 ablation**: **TERN** (2612.18284)을 MIP, ATHENA와 함께
   - **실행 전 리허설**: **RUA-RSI** (2612.43061, 보류 장면 640개)를 스크리닝의 StageCraft / Rehearse, Then Act / RehearseBot과 함께
   - **실험 설계**: **ActBridge** (2612.44558)는 규칙 준수 비용(−22.3점)과 실행 간 분산을 보고한다. 2612.32182는 IK 솔버 설정만으로 82.8 → 47.5이므로 솔버 설정도 버전 고정 대상인지 확인
   - 안전 축(2번)에 **RoboNCAP** (2612.44596), **2612.45801** 추가

**A″. (2026-12-30 2차) 전체 검토 권장 15건** (`survey/candidates.md` 둘째 표). 하네스 검색어로 다시 찾은 것이다. A, A′와 같은 질문끼리 묶는다:
   - **두께** (공백 3): **Lento** (2612.18627)의 Astra 인터페이스 비교. 최소 인터페이스와 제한 없는 코딩이 거의 같다 (ORA, Robo-Pi와 함께)
   - **위임 단위** (공백 2): **LoopVLN** (2612.08956)의 행동 예산 4 → 48, **STAGE** (2611.35981)의 VLA 문맥 유지
   - **실행 전 검사**: **iKUN** (2612.18240), **ARISE** (2612.24235)를 RUA-RSI와 함께
   - **메모리 요소 분리**: **EmbodiedBrain** (2611.39655), **CaAP** (2611.40563), **RecurNav** (2611.39306, 재시도 효과 분리)를 LEAF, Uni-MemRSI와 함께
   - 안전 축(2번)에 **PhysicalHarm** (2612.10080), **LBJ-Bench** (2611.41406), AGAC (2611.40914) 추가
   - 실험 설계: **Grounded RSI** (2611.39595)의 검출 가능한 최소 차이 계산을 표본 크기 결정에 참고

**A. (2026-12-28 신규, 최우선) 전체 검토 권장 15건** (`survey/candidates.md` 첫 표)을 `survey-triage`로. 먼저 볼 것:
   - **Robo-Pi** (2612.38661), **X-Harness** (2611.34778): 하네스 두께 × 모델 등급 (공백 3)
   - **LongRua-Mech** (2612.36158), **GroundedRUA** (2612.41331): 검증 / 진행 연속성 게이트의 같은 모델 ablation (공백 4, 6)
   - **RUIBench** (2611.31115): 인터페이스만 교체. 아래 1번 Show-Harness와 함께 보면 JustRUA와의 상충을 풀 수 있다
   - 재검토: **HomeBody** (논문 공개), **2AM v3** (메모리 ablation 추가, transfer)
   - **ATHENA** (2612.27944)는 정지 검증이 도움이 안 됐다고 보고한다. 결론 5번의 반례인지 확인
   - 안전 축(2번)에는 **RAC-Nav** (2612.28726)와 candidates.md Context의 안전 논문 6편을 추가
   - 실험 설계: RoboDojo 에이전트 트랙은 **34개 태스크, 태스크별 입력 금지**. 우리 프로토콜을 이 기준에 맞출지 결정

0. **survey-watch 2026-11-25 남은 후보**: 상위 5건(Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook)은 같은 날 격상 완료. 남은 6건을 `survey-triage`로: **ACAP** (동시성, 실험 공백 5), **Tripwire**, ForceHarness, RobotUse, 2611.09030 (transfer 후보), MIP. 기존 스크리닝 행의 아이디어(HomeBody, Unitree RobotSkills, RegenHarness, Inspect Robots, KnowBody, COAP)를 `survey/design-notes.md`로 옮길지 결정
   - **K1 헤드라인 변경 반영 완료**: v2에서 짝지은 60건 Astra 63.3 → 93.3 (p≈1.2×10⁻⁴). 3절 결론 4번의 근거가 더 강해짐
1. **candidate 재검토 2건** (RAX는 2026-11-25 격상 완료)
   - **Show-Harness** (2609.10522): 시맨틱 행동 단위 + 플러그인 ablation. JustRUA의 "시맨틱은 손해"와 상충하는 부분 확인
   - **OpenRUA** (2610.02459): 최소 인터페이스(ROS 2 터미널만) 사례. 하네스 두께 패턴의 근거가 되는지 확인
2. **안전 축 조사 → `survey/axis-safety.md`**: 근거가 가장 얇은 축이다. **(2026-11-25 survey-watch) 새 1순위 근거: LEASH (2611.14115, 같은 플래너로 3단 게이트 유무, 6개 모델)**. 보조: SafeHarness (2609.20822), Auriga 진입 게이트, Tripwire, 거부율 연구 2건 (2610.14043, 2611.11438: 모델 거부는 안전 경계가 아님), 생태계의 실행 전 MuJoCo 검사 MCP 서버들 (`survey/ecosystem.md`). RAX(백엔드 검사 + 한계 이름 반환, 실물 코드 `real/franka` 브랜치), RoboProbe(실물 위험 행동으로 평가 중단), uni(`unsafe_motion`), HexaShell(샌드박스, dry-run), Astranomy(호스트 검증, 안전 정지), Inspect Robots(가드), RegenHarness(실패 시 닫히는 거부), KnowBody(바꿀 수 없는 제약 S), Unitree RobotSkills(해제 전 사람 확인, 워치독), AMP1(충돌 검사가 선택 사항) 비교
3. **`full*` → `full` 보강**: HexaShell v4 나머지 부록, uni 부록 A–G 원문, AMP1 S7 / Table S3, RoboProbe 논문 §4 이후, Astranomy arXiv 공개 여부. HomeBody 논문 공개 여부 (candidates.md 재검토 조건)
4. **미검증 후보 스크리닝**: Harness VLA (2607.08448), Zetta (2608.16590), RACaP (2609.29394), Agent as Policy (2609.12541), PhysEvo (2610.08995) 등
5. **로드맵 2단계 착수 준비**: `synthesis.md`의 코어 / 플러그인 표를 바탕으로 프레임워크 스펙 초안 작성. 벤치마크는 RoboDojo 공식 프로토콜을 1순위로 두고, 설치 가능 여부와 GPU 요구 사항, 라이선스 확인 ([RoboDojo](https://github.com/robodojo-benchmark/RoboDojo), [RoboProbe](https://github.com/RoboProbe/RoboProbe), [uni-robot-agent](https://github.com/Open-RUA/uni-robot-agent)는 코드 공개됨)

## 5. 작업 노하우

- 논문 읽기는 `web-fetch` 에이전트에 맡긴다. arXiv HTML(`https://arxiv.org/html/<id>`)은 **약 40k자 단위로 잘리므로** 오프셋을 옮겨 가며 끝까지 읽으라고 명시한다.
- **도구가 만든 요약은 자주 틀린다.** "섹션이 없다"고 잘못 말하는 경우가 많다. 그래서 "원문에서 본 수치만 VERIFIED, 나머지는 UNVERIFIED"로 보고하게 지시한다.
- 여러 편을 병렬로 읽을 때는 한 메시지에 에이전트 호출을 여러 개 넣는다. 결과가 너무 짧게 오면 SendMessage로 전체 보고서를 다시 요청한다.
- 하네스 파일은 **`survey-write` 스킬**로 쓴다 (2026-11-25 새 형식, 형식 예시는 Reins. 내용·레이아웃은 엔트리마다 새로 도출). 핵심: 1. 전체 구조(동시에 도는 객체를 행으로, 시간은 왼→오른쪽인 메인 다이어그램 + 읽는 규칙 + 한 사이클 설명) → 2. 구성 요소별 딥다이브(메인에서의 위치 그림 + 내부 구조 그림) → 3. 평가와 기여(번호 붙은 결론 소제목 + 줄글) → 부록. 다이어그램은 전부 inline Mermaid, 메인 그림과 위치 그림은 `scripts/flow_maps.py`로 스펙 하나에서 생성, `scripts/check_mermaid.py`로 페이지 폭 가독성(축소 비율 ≥ 0.72) 확인. 다른 엔트리와 `_template.md`는 아직 예전 형식이다.
- 에이전트가 그림을 못 읽으면 이미지 URL만 가져오게 하고, 저장된 파일을 Read로 직접 본다 (Reins Fig. 1, 2를 이렇게 확인).
- 표 칸 안의 `|`는 행을 깨뜨린다. `∣`(U+2223)로 바꾼다.
- 아카이브를 바꾸면 함께 갱신할 곳: `README.md` 표와 insights, `candidates.md`, `synthesis.md`, (메모리 관련이면) `axis-memory.md`. 그리고 이 HANDOFF.md

## 6. 다음 세션 시작 프롬프트 (복사해서 사용)

```
robospine 레포 작업을 이어서 하자. 먼저 CLAUDE.md와 HANDOFF.md를 읽고 현재 상태를 파악해줘.
그다음 HANDOFF.md "4. 다음 할 일"의 A(Robo-Pi, X-Harness, LongRua-Mech, GroundedRUA, RUIBench)와 A′(ORA, TERN, 3DWorld-Nav, RUA-RSI, ActBridge), A″(Lento, STAGE, EmbodiedBrain, iKUN, ARISE)부터 survey-triage 스킬로 진행해줘.
격상하면 survey-write 스킬로 harnesses/ 파일을 쓰고 README·synthesis·candidates 갱신까지 해줘.
끝나면 2번(안전 축 조사, survey/axis-safety.md)으로 넘어가자.
작업 단위마다 결과를 요약해서 보여주고, 커밋 전에 확인받아줘.
```
