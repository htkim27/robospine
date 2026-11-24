# HANDOFF — 다음 세션 인계

> 마지막 갱신: 2026-11-24
> 다음 세션은 이 문서와 `CLAUDE.md`를 먼저 읽고 시작한다.

## 1. 지금 어디까지 왔나

**현재 단계**: 로드맵 1단계 "Survey & Archive" ([README.md](README.md#roadmap)). 아카이브의 골격과 핵심 인사이트 정리는 끝났고, 남은 일은 보강과 재검토다.

| 산출물 | 상태 |
|---|---|
| `survey/harnesses/` | 아카이브 **17개** (core 15, transfer 2). 파일명 `YYYY-MM-DD_<name>.md` (v1 제출일) |
| `survey/candidate-notes/` | 격하된 4개의 노트 (RoboHarness Huang / Qu, 2AM, Matrix with Steps) |
| `survey/candidates.md` | **아카이브 판단 기준** + 격하 / 스크리닝 / 미검증 후보와 사유 |
| `survey/synthesis.md` | 축별 패턴 9개, RoboDojo 현황표(같은 Astra 기준), 코어 / 플러그인 잠정 표, 실험 공백 7개 |
| `survey/axis-memory.md` | 메모리 축 설계. M0–M2는 코어, M3–M5는 플러그인 |
| `README.md` | Survey Archive 표(Axes 열 포함), Key insights 7개, Open gaps |

**검증 상태**
- `full`: VIA, AMP1, uni-robot-agent, BATON, Reins, Gamma, MeMoREval, RoboMME, SimplEvo
- `full*` (일부 부록 미확인): K1, Astranomy, HexaShell, ASPIRE, EBench, EmbodiedEvo, JustRUA
- `abs+`: RoboProbe L3

## 2. 꼭 지킬 것 (CLAUDE.md 요약)

- 목적: 공개된 하네스를 근거로 **가장 안정적이고 효과적이며 확장 가능한 long-horizon 하네스**를 만든다. 타깃은 **프런티어 API 모델이 학습 없이 로봇을 쓰는 것**이다.
- 아카이브 기준: `core`(프런티어 모델이 상위 제어자, 학습 없음)이면서 **측정된 축 근거**가 있어야 한다. transfer는 다른 곳에 없는 ablation이 있을 때만 받는다.
- 수치는 1차 출처 원문으로만 확인한다. README 전용 수치나 요약에서 읽은 수치는 표시를 붙인다.
- 커밋과 PR에 Claude attribution 줄을 넣지 않는다.

## 3. 지금까지의 핵심 결론 (한 줄씩)

1. 같은 모델에서 **하네스가 상한을 정한다** (Astra RoboDojo SR 22.5 → 69.9 HexaShell, 점수 29.0 → 51.9 uni).
2. **하네스의 두께는 모델 강도에 맞춰야 한다**: 보조 도구는 강한 모델에 손해, 약한 모델에 이득 (AMP1, VIA). → 보조 도구는 모델 등급별 플러그인
3. long-horizon의 1차 병목은 **결정 예산 × 지연 시간**이다 (추론이 실행 시간의 97%).
4. 절대 EEF, 짧은 모션, **기하는 LLM 바깥 코드**로 계산 (카메라 파라미터만으로 31 → 55).
5. 실패는 **전환 지점과 확인 안 된 done**에 몰린다 → 결정론적 검증 게이트
6. 메모리: 코어는 원본 로그 + 텍스트 전체 / 이미지 제한 + 검증된 태스크 상태. 연습 기반 메모리는 가장 큰 레버지만 태스크별이다.
7. 비용과 지연 시간은 1급 지표다.

## 4. 다음 할 일 (우선순위 순)

1. **candidate 재검토 3건** (`candidates.md`의 "재검토 후보")
   - **RAX** (2610.22496): RoboDojo 78.3. 본문 정밀 확인, 특히 제어 모델명과 태스크별 탐색 예산. 기준을 충족하면 격상
   - **Show-Harness** (2609.10522): 시맨틱 행동 단위 + 플러그인 ablation. JustRUA의 "시맨틱은 손해"와 상충하는 부분 확인
   - **OpenRUA** (2610.02459): 최소 인터페이스(ROS 2 터미널만) 사례. 하네스 두께 패턴의 근거가 되는지 확인
2. **안전 축 조사 → `survey/axis-safety.md`**: 근거가 가장 얇은 축이다. Inspect Robots(가드), RegenHarness(실패 시 닫히는 안전 거부), RAX(백엔드 한계), HexaShell(샌드박스, dry-run), KnowBody(바꿀 수 없는 제약 S), AMP1(충돌 검사가 선택 사항) 비교
3. **`full*` → `full` 보강**: JustRUA 부록 G–I, EBench 부록 B.3–E, Astranomy §4.2–7 (도구로 못 읽음, PDF가 나오면 재시도), HexaShell 부록 I–K, RoboProbe 논문(2609.24170 추정) 확인
4. **미검증 후보 스크리닝**: Harness VLA (2607.08448), Zetta (2608.16590), RACaP (2609.29394), Agent as Policy (2609.12541), PhysEvo (2610.08995) 등
5. **로드맵 2단계 착수 준비**: `synthesis.md`의 코어 / 플러그인 표를 바탕으로 프레임워크 스펙 초안 작성. 벤치마크는 RoboDojo 공식 프로토콜을 1순위로 두고, 설치 가능 여부와 GPU 요구 사항, 라이선스 확인 ([RoboDojo](https://github.com/robodojo-benchmark/RoboDojo), [RoboProbe](https://github.com/RoboProbe/RoboProbe), [uni-robot-agent](https://github.com/Open-RUA/uni-robot-agent)는 코드 공개됨)

## 5. 작업 노하우

- 논문 읽기는 `web-fetch` 에이전트에 맡긴다. arXiv HTML(`https://arxiv.org/html/<id>`)은 **약 40k자 단위로 잘리므로** 오프셋을 옮겨 가며 끝까지 읽으라고 명시한다.
- **도구가 만든 요약은 자주 틀린다.** "섹션이 없다"고 잘못 말하는 경우가 많다. 그래서 "원문에서 본 수치만 VERIFIED, 나머지는 UNVERIFIED"로 보고하게 지시한다.
- 여러 편을 병렬로 읽을 때는 한 메시지에 에이전트 호출을 여러 개 넣는다. 결과가 너무 짧게 오면 SendMessage로 전체 보고서를 다시 요청한다.
- 새 시스템 파일은 `survey/harnesses/_template.md` 형식을 쓴다. 헤더에 **Tier / 축 / 검증 상태(읽은 범위)**를 꼭 적는다.
- 아카이브를 바꾸면 함께 갱신할 곳: `README.md` 표와 insights, `candidates.md`, `synthesis.md`, (메모리 관련이면) `axis-memory.md`. 그리고 이 HANDOFF.md

## 6. 다음 세션 시작 프롬프트 (복사해서 사용)

```
robospine 레포 작업을 이어서 하자. 먼저 CLAUDE.md와 HANDOFF.md를 읽고 현재 상태를 파악해줘.
그다음 HANDOFF.md "4. 다음 할 일"의 1번(candidate 재검토: RAX, Show-Harness, OpenRUA)부터 진행해줘.
각 논문은 web-fetch로 본문 끝까지 원문 확인하고, candidates.md의 아카이브 기준으로 격상 여부를 판단한 뒤,
격상하면 harnesses/ 파일 작성과 README·synthesis·candidates 갱신까지 해줘.
끝나면 2번(안전 축 조사, survey/axis-safety.md)으로 넘어가자.
작업 단위마다 결과를 요약해서 보여주고, 커밋 전에 확인받아줘.
```
