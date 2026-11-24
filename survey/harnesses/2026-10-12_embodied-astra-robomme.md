# Frontier VLM as Policy for Memory-Dependent Manipulation (RoboMME)

| 항목 | 내용 |
|---|---|
| 제목 | Can a Frontier VLM Serve as a Robot Policy for Memory-Dependent Manipulation? |
| 저자 / 기관 | Jack B. Jedlicki, Amish Sethi, Heng Yang / Harvard |
| 날짜 | v1: 2026-10-12, v2: 2026-10-16 |
| 링크 | arXiv: [2610.17350](https://arxiv.org/abs/2610.17350) / 코드와 로그: [embodied-astra-robomme](https://github.com/jackbjed/embodied-astra-robomme) / 프로젝트: [embodied-astra.github.io](https://embodied-astra.github.io) |
| 구분 | study |
| 검증 상태 | full (v2 HTML 본문 전체를 원문으로 읽음) |

## 한 줄 요약

동결된 GPT-6 Astra에게 **에피소드 전체를 컨텍스트로** 준다. 정면 카메라를 일정 간격으로 샘플링한 프레임, 현재 손목 프레임, 모델 자신의 이전 응답 전부가 들어간다. 이 상태로 EEF 웨이포인트를 내게 했더니 RoboMME에서 92.1%를 기록했다. 사람 기준(90.5%)과 리더보드 1위(60.8%)보다 높다.

## 메모리 조건

- **비교한 메모리 조건이 없다.** 이 논문의 가장 중요한 한계다.
- 메모리 구성
  - 정면 카메라 256×256을 stride 3(0.15초)으로 샘플링
  - 현재 손목 프레임
  - 모델 자신의 이전 응답 전부. 응답에는 무슨 일이 있었는지에 대한 서술과 행동이 담긴다.
  - 요약하거나 버리는 것은 없다.
- 비용: 에피소드당 이미지 중앙값 148장, 최종 입력 중앙값 16.5k 토큰, 에피소드당 약 $0.39 (가격은 가정치)
- 저자들도 메모리 메커니즘을 주장하지 않는다. 최신 관측만 / 이미지만 / 텍스트만 / 최근 창 같은 ablation은 향후 과제로 남겼다 (§7).

## 핵심 결과

| 설정 | 수치 | 출처 |
|---|---|---|
| RoboMME 800 에피소드 | **92.1%** (737/800). 사람 90.5, PonderPounce-9B 60.8, 3단 시스템(Astra + VLA + 모니터) 79.1 | Table 1–2 |
| 실패 63건 | **너무 이른 완료 선언 25건**, StopCube 버튼 문제 23건, 도달 불가 4건, 플래닝 실패 5건 | §5, App. A |
| 오라클 플래너 설정에서 프레임 밀도 높이기 | Astra는 크게 향상(173 → 289), GPT-4o는 유의하지 않음 | Table 4 |

## Long-horizon / 메모리 관점

- RoboMME 정도의 길이(에피소드 중앙값 약 240 스텝)에서는 **전체 컨텍스트만으로 메모리 문제가 대부분 풀린다.** 강한 프런티어 모델이라는 전제가 붙는다.
- 남은 실패의 1위는 기억이 아니라 **확인하지 않은 완료 선언**이다. EBench, Gamma와 같은 결론이다.
- 테스트 세트에서 개발과 튜닝을 했고(프레임 밀도, 프롬프트 노트), 시드는 1개다.

## 메모

- 전체 컨텍스트가 어디까지 버티는지가 우리 실험의 핵심 질문이 된다. RoboMME(240 스텝)에서는 버티고, RoboMemArena(1,000 스텝 이상)나 EBench long에서는 별도 메모리가 필요해 보인다.
