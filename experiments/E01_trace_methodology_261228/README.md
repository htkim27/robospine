# E01 · 로봇에게 경험을 어떻게 줄까: 원본검색 VS 계층요약

**[글 읽기 (영상과 데모 포함)](https://htkim27.github.io/robospine/e01/)**

[![경험 없음 42%, 원본검색 54%, 계층요약 68%](report_4/media/share.png)](https://htkim27.github.io/robospine/e01/)

LLM이 코드로 로봇을 제어하는 로봇 에이전트에게 과거의 실행 경험을 줄 때, **필요한 원본을 검색해 주는 것과 전체를 요약해 주는 것 중 무엇이 더 나을까?**

## 한눈에 보기

| 방식 | 로봇이 받는 것 | 처음 보는 복합 동작 성공률 |
|---|---|---|
| 경험 없음 | 없음 | 42% (21/50) |
| 원본검색 | 검색기와 LLM이 고른 성공 로그 3–5개를 원본 그대로 | 54% (27/50) |
| **계층요약** | 성공 로그 89개 전체를 실패 로그와 비교하며 압축한 문서 하나 | **68% (34/50)** |

- **필요한 경험이 빠짐없이 들어가야 성능이 올랐다.** 원본검색은 필요한 로그를 모두 찾은 작업에서는 60%에서 90%로 올랐지만, 하나라도 빠뜨린 작업에서는 38%에서 45%로 오르는 데 그쳤다.
- **맞지 않는 경험은 주지 않는 것보다 못할 때도 있었다.** 경험 없이 5번 모두 성공한 차 쟁반 차리기를 원본검색은 2번만 성공했다.
- **모아 둔 적 없는 동작은 어느 방식으로도 어려웠다.** 전자레인지로 데우는 작업 2종은 세 방식을 합쳐 30회 중 2회만 성공했다.

## 실험 조건

| 항목 | 내용 |
|---|---|
| 하네스 | [HexaShell](https://github.com/HexaFuture/HexaShell) ([고정한 버전](../../harnesses/hexashell/README.md)) |
| 벤치마크 | [RoboCasa365](https://robocasa.ai) 시뮬레이션 |
| 로봇을 제어하는 LLM | Gemini 4 Neon (effort low) |
| 로그 선택과 요약 | Claude Opus 5.6 (effort medium) |
| 경험 | 기본 동작 18종, 주방 5곳에서 모은 성공 로그 89개 |
| 평가 | 복합 동작 10종 × 새로운 주방 5곳, 방식마다 50회 |

**읽을 때 주의할 점:** 하네스, 벤치마크, 로봇을 제어하는 LLM이 하나씩이고 시뮬레이션 결과다. 계층요약이 경험 없음보다 높다는 것은 통계적으로도 분명하지만, 계층요약과 원본검색의 차이(14%p)는 방식마다 50회인 이 표본만으로는 확정할 수 없다. 자세한 통계는 [EXPERIMENTS.md](EXPERIMENTS.md)에 있다.

## 어디에 무엇이 있나

| 보고 싶은 것 | 위치 |
|---|---|
| 읽기 쉬운 글 | [웹 페이지](https://htkim27.github.io/robospine/e01/) (원본: [report_4/](report_4/)) |
| 연구 질문, 공통 방법, 종합 결과 | [EXPERIMENTS.md](EXPERIMENTS.md) |
| 경험 없음과 원본검색 | [E01_15_main_api/](E01_15_main_api/EXPERIMENTS.md) |
| 계층요약 | [E01_16_contrast_api/](E01_16_contrast_api/EXPERIMENTS.md) |
| 경험으로 쓴 성공 로그 89개 | [pool/](pool/README.md) |
| 검색이 필요한 로그를 찾았는지 채점한 기준 | [retrieval_labels/](retrieval_labels/README.md) |
| 로그를 모으고 시험한 준비 실험 | [EXPERIMENTS.md의 하위 실험 표](EXPERIMENTS.md) |

글을 고칠 때는 `report_4/template.html`이나 `make_report_4.py`를 고치고 `./make_report_4.py`로 다시 만든다. 이 명령에는 Git에 넣지 않은 전체 실행 기록(`runs/`)이 필요하다.
