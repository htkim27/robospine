# EmbodiedEvo

| 항목 | 내용 |
|---|---|
| 제목 | EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence |
| 저자 / 기관 | Wenyi Li (리드) 외 10명 / Navers Lab, Einsia.AI, Tsinghua |
| 날짜 | v1: 2026-10-13, v2: 2026-10-14 |
| 링크 | arXiv: [2610.18867](https://arxiv.org/abs/2610.18867) / 프로젝트: [lab.einsia.ai/embodiedevo](https://lab.einsia.ai/embodiedevo) / 코드: 명시 없음 |
| 구분 | harness (코딩 에이전트 + 태스크 간 메모리) |
| 검증 상태 | full* (§1–§4.2와 Table 1–3은 원문으로 읽음, §4.3–6과 부록은 요약만 읽음) |

## 한 줄 요약

코딩 에이전트가 태스크별 연습 장면(Playground)에서 코드 형태의 **Skill**과 진단 메모 형태의 **Lesson**을 작성한다. 이를 읽기 전용으로 고정해서, 처음 보는 레이아웃을 받는 새 에이전트에게 준다.

## 메모리 구조

- **에피소드 내부**: 로봇 상태, Python 변수, 함수 정의가 유지된다. 실행 기록을 읽을 수 있고, `scratch/`에 계획을 적을 수 있다.
- **태스크 간**
  - Skills: 매개변수화된 실행 가능 절차. 전제조건, 한계, 근거를 함께 적는다 (요약에서 읽음).
  - Lessons: 적용 조건, 실패 양상, 복구 방법, 확인할 것
  - Playground에서는 쓰기 가능, Test에서는 읽기 전용이고 reset도 막혀 있다.
- **검증**: Skill은 실험 근거를 인용해야 한다 (요약에서 읽음). 공식적인 등록 심사는 명시되지 않음
- **참고한 아이디어**: Reflexion, ExpeL, ReasoningBank, Voyager, RATs, ASPIRE

## 핵심 결과

| 설정 | 수치 | 출처 |
|---|---|---|
| RoboDojo 전체 | **44.48 / SR 37.82** (VPP2 39.26, PhysicalRSI 36.27, Astra 28.97) | Table 3 |
| Memory 차원 | **71.90** (Astra 43.04, PhysicalRSI 46.74, VPP2 56.01) | Table 3 |
| Long-horizon 차원 | 37.20 (VPP2 56.28, Astra 21.45) | Table 3 |
| Skills / Lessons vs 원본 히스토리 | 38.64 @ $5.73 vs 36.41 @ $12.20, 비용 53% 절감 (요약에서 읽음) | Table 8 |
| 다른 모델로 전이 | Sol +8.86p, Luna +5.50p | 초록 |

## Long-horizon / 메모리 관점

- 정제된 Skills와 Lessons가 원본 히스토리보다 성능은 비슷하거나 낫고 비용은 절반이다.
- Memory 차원에서 이득이 가장 크다.
- 공정성
  - **평가하는 42개 태스크와 같은 태스크에서 연습한다.** 레이아웃만 다르다.
  - 시드 1개
  - 저자들이 돌린 Astra 수치(개발 세트 8.50%)가 공개 수치(22.48%)보다 크게 낮은데, 이유가 검증되지 않았다.

## 메모

- SimplEvo, ASPIRE와 같은 계열이다. **태스크별 연습으로 메모리를 만들고, 고정한 뒤 테스트하는** 패러다임이다. 제로샷과 공정하게 비교하려면 연습 예산을 별도 축으로 보고해야 한다.
