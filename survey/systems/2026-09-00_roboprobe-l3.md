# RoboProbe / Official L3 Inspect EEF

| 항목 | 내용 |
|---|---|
| 제목 | RoboProbe: An Agentic Robot Manipulation Codebase for LLM-as-Policy |
| 저자 / 기관 | GitHub org "RoboProbe". 개인 저자는 레포에 명시되지 않음 |
| 날짜 | 레포 배너 "NEWS · SEP 2026" |
| 링크 | 코드: [RoboProbe/RoboProbe](https://github.com/RoboProbe/RoboProbe) (in-tree는 Apache-2.0, 최종 라이선스 TBD) / 관련 논문: JustRUA가 Zhang et al. 2026, arXiv:2609.24170으로 인용 (미확인) |
| 구분 | harness (기준선) + taxonomy |
| 시기 | post-Astra. GPT-6 Astra의 RoboDojo 공식 엔트리 |
| 검증 상태 | abs+ (레포 README와 하네스 README 확인. RoboDojo 리포트 페이지는 본문이 로드되지 않음) |

## 한 줄 요약

RoboDojo에서 GPT-6 Astra를 정책처럼 평가하기 위한 공식 기준 하네스다. RGB만 쓰고, 도구는 `move_eef`와 `give_up` 두 개, 이미지는 최근 2개 관측만 유지한다.

## Taxonomy

- RoboProbe는 행동 경로에 무엇이 들어 있는지로 시스템을 분류한다.
  - **L3**: 행동 경로에 사전학습 정책이 없다. 모든 행동이 LLM 호출과 비학습 하네스로 결정된다.
  - **L2**: LLM이 동결된 사전학습 정책을 보조한다. 순위에는 포함되지만 레포에 L2 레퍼런스는 없다.
  - L0와 L1은 읽은 자료에서 정의를 찾지 못했다.

## 아키텍처 (L3 Inspect EEF)

- **에이전트 루프**: 한 번 결정하면 도구를 호출하고, 하네스가 모션을 계획해서 끝까지 재생한 뒤 새 관측을 반환한다.
- **입력**: RGB 카메라 3대(헤드, 양 손목). grasp-point 자세와 양팔 관절 상태. 공식 지시문과 태스크 레시피
- **주지 않는 것**: 깊이, 물체 자세, 레이아웃 메타데이터, 보상
- **도구**
  - `move_eef`: 팔마다 7차원(x, y, z, pitch, roll, yaw, gripper)으로 양팔 14차원. 월드 좌표계 절대 grasp-point 목표. 지정하지 않은 차원은 현재 값 유지
  - `give_up`: 복구할 수 없다고 판단하면 에피소드 종료
- **모션**: grasp-point를 flange 자세로 변환 → cuRobo로 계획 → 관절 단위로 재생. 모션당 스텝 상한은 없다.
- **컨텍스트**: 이미지는 최근 2개 관측만 남기고 텍스트 기록은 전부 유지한다 (JustRUA §2.1)
- **예산**: LLM 호출 170회, 벤치마크 제어 스텝 500회
- **안전**: 명시 없음

## 주요 결과

| 지표 | 값 | 출처 |
|---|---|---|
| GPT-6 Astra 성공률(SR), 전체 2,100 에피소드 | 22.48% | RoboProbe README |
| GPT-5.5 성공률 | 0.88% | RoboProbe README |
| 종합 점수, 전체 평가 | 29.0 | JustRUA Table 1 각주 |
| 차원별 점수 | Gen 33.4 / Prec 12.7 / **Long 21.5** / Mem 43.0 / Open 34.4 | JustRUA Table 1 각주 |
| 111-에피소드 평가 세트 | 29.7 | JustRUA Table 1 |

## Long-horizon 관점

- Long-horizon 21.5점은 다섯 차원 중 두 번째로 낮다. Precision 다음이다.
- 이 하네스는 이후 대부분의 비교 연구가 출발점으로 삼는 **기준선**이다.

## 메모

- **Gemini 리포트와 다른 점**
  - 리포트는 "28.97점 / 22.48% SR"이라고 했다. 22.48%가 SR인 건 맞고, 종합 점수는 JustRUA 기준 29.0이다.
  - 리포트의 "실물 평가 중단(하드웨어 파손)"은 읽은 1차 자료에서 찾지 못했다. RoboDojo 리포트 페이지를 다시 확인해야 한다.
- RoboDojo 리더보드는 에이전트 엔트리에 시뮬레이터 깊이를 허용하지 않는다 (JustRUA §5.2). 우리 실험 설계에서도 지켜야 할 제약이다.
