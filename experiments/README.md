# 실험

| 실험 | 질문 | 결과 | 읽기 |
|---|---|---|---|
| [E01](E01_trace_methodology_261228/README.md) | 로봇에게 경험을 줄 때, 필요한 원본을 검색해 주는 것과 전체를 요약해 주는 것 중 무엇이 더 나을까? | 경험 없음 42%, 원본검색 54%, 계층요약 68% | [글](https://htkim27.github.io/robospine/e01/) · [방법과 데이터](E01_trace_methodology_261228/EXPERIMENTS.md) |

아래는 실험을 만들고 돌리는 사람을 위한 안내다. 현재 하는 일은 [TODO.md](TODO.md)에 있다.

## 구조

```
harnesses/hexashell/                 하네스 버전 고정과 설치
experiments/
├── TODO.md                          지금의 작업 상태 (하나만 둔다)
├── exp                              관리 명령
├── common/                          실행기, agy·API 어댑터, 상태 기록, trace 변환, 영상, 문서 틀
└── E01_trace_methodology_261228/    큰 실험: RQ 단위, 시작한 날짜
    ├── EXPERIMENTS.md               전체 목적, RQ, 공통 방법, 종합 결과
    ├── report.html                  하위 실험의 결과와 영상을 모은 페이지
    └── E01_01_agy_smoke/            하위 실험: 실제로 실행하는 단위
        ├── EXPERIMENTS.md           목적, RQ, 방법, 벤치마크, 지표, 결과, 결론, 한계
        ├── config.yml               태스크, 시드, 조건, 모델, 한도
        ├── results.csv              실행마다 한 줄 (자동)
        ├── videos/                  예시 영상 최대 10개 (자동)
        └── report.html              영상과 결과 (자동)
runs/                                모든 실행의 전체 기록과 영상 (Git 제외)
```

## 순서

```bash
experiments/exp new-study NAME "제목"      # 새 RQ: E02_NAME_날짜
experiments/exp new E01 NAME "제목"        # 하위 실험: E01_06_NAME
# EXPERIMENTS.md의 방법과 config.yml을 쓰고 커밋한다
experiments/exp run E01_02                 # 남은 것만 실행하고 영상과 보고서까지 만든다
experiments/exp check                      # 빠지거나 어긋난 것을 찾는다
```

`run`은 중단해도 된다. 다시 실행하면 끝나지 않은 것부터 이어서 한다. 방법을 정하기 전에 시험해 볼 때는 `--draft`를 붙인다. 이 결과는 남지만 집계에 들어가지 않는다.

## 실행 하나에 남는 것

`runs/<큰 실험>/<하위 실험>/<실행>/`에 모두 있다.

| 파일 | 내용 |
|---|---|
| `run.json` | 설정, 커밋, 결과, 토큰 |
| `trace.json` | 모델이 받고 생각하고 쓰고 실행한 것 전부와 스텝별 상태. `agy`와 API가 같은 형식 |
| `trace.md` | 같은 이야기를 글로 옮긴 것 |
| `video.mp4` | 로봇의 실제 속도로 그린 영상 |
| `record/`, `sim/`, `agy_state/` | HexaShell의 원본 기록, 스텝별 시뮬레이터 상태, `agy`의 대화 원본 |

모델은 `config.yml`의 `via`로 고른다. `agy`는 구독 한도로, `api`는 `api_base`와 `api_key_name`(저장소 맨 위 `.env`에 있는 줄의 이름)으로 돈다. 키는 요청 헤더에만 들어가고 환경 변수와 기록에는 남지 않는다. OpenRouter에서는 `api_provider`로 제공사를 하나로 고정하고, `max_usd`를 넘으면 새 실행을 시작하지 않는다. 변환기를 고치면 `exp trace`로 옛 실행의 trace를 다시 만든다.

## 규칙

1. **방법을 먼저 커밋한다.** `exp run`은 커밋되지 않은 방법으로는 실행하지 않는다.
2. **숫자는 `results.csv`에서만 나온다.** 문서의 결과 표는 `exp report`가 쓴다. 손으로 고치지 않는다.
3. **실패하거나 중단된 실행도 지우지 않는다.** 집계에는 태스크, 시드, 조건마다 시스템 오류 없이 끝난 첫 실행만 들어간다.
4. **영상과 trace가 없는 실행은 끝난 것이 아니다.** trace에서는 무엇도 골라내지 않고, 없는 정보는 없다고 적는다. 영상은 실행 중 저장한 스텝별 상태로 그리므로 실행을 느리게 하지 않는다.
5. **끝난 실험은 고치지 않는다.** 조건이 바뀌면 새 번호를 만든다.

## 조건 하나만 먼저 돌리기

조건에 `blocked: "이유"`를 쓰면 `exp run`이 그 조건을 돌리지 않는다. 방법이 정해진 조건만 `--condition`으로 먼저 돌릴 때 쓴다. 나머지 조건은 방법을 커밋하면서 `blocked`를 지운다.

## 경험 넣기

조건에 `notes: notes/<이름>`을 쓰면 하위 실험 폴더의 `notes/<이름>/<태스크>.md`가 태스크 카드의 "Notes for this task"에 그대로 들어간다. 어떤 시드에만 다른 글을 주려면 `<태스크>_s<시드>.md`를 함께 둔다. 태스크마다 시드가 다르면 `seeds: {TaskA: [0, 1], TaskB: [2]}`처럼 쓴다. HexaShell은 고치지 않는다. 글은 실행 전에 커밋해야 하고, 실행마다 해시가 `run.json`에 남는다. `exp check`는 모델이 받은 카드에 글 전체가 들어 있는지 확인한다. 원본 기록을 넣는 글은 `common/raw_notes.py`로 고정된 묶음에서 만든다.

`TODO.md`는 작업을 시작할 때 읽고, 상태가 바뀔 때마다 고친다. 끝난 일은 실험 문서로 옮기고 TODO에서는 지운다.
