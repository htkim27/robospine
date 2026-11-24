# MeMoREval: What Should Embodied Agents Remember?

| 항목 | 내용 |
|---|---|
| 제목 | What Should Embodied Agents Remember? Benchmarking and Evaluating Memory Modality for Embodied Agents |
| 저자 / 기관 | Junxiang Wang, Yuchen Liu 외 9명 / Dexmate, CMU, Purdue |
| 날짜 | v1: 2026-10-08 |
| 링크 | arXiv: [2610.12561](https://arxiv.org/abs/2610.12561) / 코드: [jimwang418/MeMoREval](https://github.com/jimwang418/MeMoREval) / 프로젝트: [MeMoREval.github.io](https://MeMoREval.github.io/) |
| 구분 | benchmark + study (메모리 모달리티 비교) |
| 검증 상태 | full (본문과 부록 B까지 원문으로 읽음) |

## 한 줄 요약

LLM 에이전트가 먼저 정해진 경로로 실내를 둘러보며 경험을 기록하고, 그 뒤 새 관측 없이 질문에 답하거나 행동 계획을 낸다. 이때 메모리를 무엇으로 저장할지(텍스트, 생성된 설명, 프레임, 프레임 + 씬그래프)를 비교한다. LLM 메모리 시스템(A-MEM, Mem0, wiki 등)을 이식한 구현도 함께 비교한다.

## 설계

- 환경: Genesis 시뮬레이터, 실내 장면 4개(방 7–9개, 물체 200–300개), Dexmate Vega 1 양팔 모바일 로봇
- 53개 태스크, 7개 범주: 물체 위치, 공간 배치, 외형 바인딩, 집합 집계, 사용자 선호, 가려진 상태, 스킬 결과
- 비교한 모달리티
  - text: writer LLM이 텍스트 관측으로 작성. 색과 질감 정보는 없음
  - desc@64/256/1024: 프레임마다 생성한 설명(토큰 예산별)
  - frames: 주석 달린 프레임 원본을 저장하고 스텝 번호로 검색
  - frames+graph: 프레임 + 씬그래프(물체 ID, 3D 위치, 지지 / 포함 관계)
- 비교한 메모리 백엔드: transcript(이동 창 방식 기록), wiki, **A-MEM, Mem0**, ObsMem
- 모델: Gemini 3.7 Flash(주 실험), GPT 5.6 Sol, GLM 5.3 Flash

## 핵심 결과

| 비교 | 수치 | 출처 |
|---|---|---|
| 모달리티별 성공률 (Gemini, 백엔드 5개 × 시드 3개) | text 39 / desc@1024 60 / **frames 70** / **frames+graph 75**. 메모리 없음 6 | Table 3 |
| 쓰기 비용 | frames는 text와 같음 (writer 호출 없이 그냥 저장) | Table 2–3 |
| 성공 1회당 읽기 비용 | frames 6.8k로 최저, desc@1024 8.0k | Table 3 |
| writer가 프레임을 골라 저장 | 유지율 8–55%, **모든 백엔드에서 자동 저장보다 낮음** | Table 6 |
| writer에게 이미지 제공 | 일관된 이득 없음 | Table 7 |
| 태스크를 여러 개 쌓았을 때 | transcript는 text 28%에서 2%로 붕괴 | Table 6 |
| 범주별 | 씬그래프는 공간 배치(+9.7)와 선호에서 이득. 프레임은 외형 바인딩(+18.0)과 물체 위치에서 이득 | Table 4 |
| 모델별 | frames+graph가 세 모델 모두에서 1위. GLM에서는 frames < desc@1024 | Table 5 |

## Long-horizon / 메모리 관점

- **기록할 때 압축하지 말고, 원본을 저장했다가 읽을 때 꺼내 쓰는 편이 낫다.** 기록 시점의 요약이나 설명은 미래 요청을 모른 채 해석을 확정해 버린다. writer가 무엇을 남길지 고르게 해도 성능이 떨어졌다.
- 구조화된 공간 정보(씬그래프)는 위치와 배치 질문에 추가 이득을 준다.
- LLM 메모리 시스템(A-MEM, Mem0)은 모달리티를 바꾸는 효과보다 **백엔드 간 차이가 작았다.** 무엇을 저장하느냐가 어떻게 저장하느냐보다 중요하다.
- 한계
  - 경험 단계와 질문 단계가 분리된 구조다. 실행 중 폐루프로 쓰는 메모리는 아니다.
  - 시뮬레이션만 사용
  - GPT와 GLM 실험은 시드 1개

## 메모

- 우리 메모리 계층 설계 근거: ① 원본 관측과 행동 로그는 **자동으로 전부 보관하고 검색 가능하게**, ② 물체 레지스트리와 씬그래프 같은 구조화 상태를 결정론적으로 유지, ③ LLM이 쓰는 요약은 보조 수단
