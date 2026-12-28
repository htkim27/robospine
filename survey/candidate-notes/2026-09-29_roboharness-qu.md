# RoboHarness (Qu 외): 시각-기하 컨트롤 패널

| 항목 | 내용 |
|---|---|
| 제목 | RoboHarness: A Simple Harness Outperforms VLA and World Action Models |
| 저자 / 기관 | Bince Qu, Wei Chen, Bo Zhang / Zhejiang University |
| 날짜 | v1: 2026-09-29, v2: 2026-10-16, **v3: 2026-11-29** (사실상 새 논문 "Minimal Coding Harness, General Robot Agents". 작업 공간 계약 + 오픈 모델 RoboCoder-27B 학습. GPT-6 Astra는 BEHAVIOR 100개 태스크 q-score 45.7 한 줄뿐이고 하네스 요소 ablation 없음 → **격하 유지**. 아래 본문은 v2 기준) |
| 링크 | arXiv: [2610.14018](https://arxiv.org/abs/2610.14018) / 프로젝트: [bincequ.github.io/RoboHarness](https://bincequ.github.io/RoboHarness) / 코드: [BinceQu/RoboHarness](https://github.com/BinceQu/RoboHarness) |
| 구분 | harness (코딩 에이전트 플러그인) |
| 시기 | post-Astra |
| 검증 상태 | full* (v2 본문과 부록 A–C는 원문으로 읽음, Table 7 후반부는 읽지 못함. 레포는 확인하지 않음) |

## 한 줄 요약

일반 LLM에게 "시각-기하 컨트롤 패널"을 준다. LLM이 2D 점을 고르면 하네스가 광류로 추적하고 깊이로 3D 좌표를 얻는다. LLM은 그 점들 사이의 키포인트 제약을 지정하고, 하네스가 이를 IK와 모션 플래닝으로 실행한다. 학습 없이 BEHAVIOR 2025에서 VLA보다 높은 점수를 냈다.

## 대상 태스크 / 벤치마크

- BEHAVIOR Challenge 2025 첫 10개 태스크, 태스크당 5개 인스턴스 (§5.1, 부록 A)
- 로봇: R1 Pro (모바일 양팔)
- 에피소드 길이: 사람 시연 평균의 2배. 4,299–37,781 tick (Table 4)
- long-horizon: 가정용 장기 태스크

## 아키텍처

- **에이전트 루프**: Claude Code 같은 코딩 에이전트 하네스에 플러그인 형태로 붙는다(`embodied_claude_code`). 루프 세부(호출 형식, 턴 제한)는 명시 없음
- **모델**: Qwen3.8-Flash-Next (실제 서빙은 FP8), Qwen3.8-27B, gpt-6-luna
- **입력**: 헤드 카메라 이미지와 추적 중인 점들의 3D 좌표
- **`track_object`** (§3.1.2): LLM이 점 선택 → 헤드 카메라 프레임에서 광류로 추적 → 깊이에 투영 → 로봇 좌표계로 역투영. 그리퍼의 세 점(양 손가락 끝, 중심)은 항상 추적한다.
- **키포인트 제약 도구** (§3.2.1, Table 1)
  - LLM이 on-hand 점(그리퍼나 쥔 물체 위), off-hand 점(장면에 고정), 제약 모드를 지정한다.
  - 모드: `coordinate`, `touch`, `linear`, `line-vertical-plane`, `plane-parallel`, `line-vertical-ground`, `face to`, `move to reach`, `grasp`
  - 솔버: 후보 샘플링 → 제약 필터 → IK 가능성 확인 → 궤적 계획 → 실행
- **미세 조정 도구** (Table 2): `adjust left/right eef pose`(Δ 6D), `adjust chassis`, `adjust height`, `adjust pitch`. 제약이 실패했을 때 보정과 복구에 쓴다.
- **스킬 문서** (Table 6): navigate-to-target, open-doors-and-drawers, pick-up-object, place-object-in-container 등 6개
- **사람이 쓴 태스크별 프롬프트**: 수행 절차와 행동 경계를 담고 있다 (§5.1, §6)
- **메모리 / 동시성 / 안전**: 명시 없음. 추적 중인 기하 상태만 유지된다.

```
사람이 쓴 태스크 프롬프트 + 스킬 문서 → LLM(코딩 에이전트 안)
  ← 헤드 이미지 + 추적 중인 3D 점
  → 2D 점 선택 → track_object(광류 → 깊이 → xyz)
  → 키포인트 제약 호출 또는 adjust_* 호출
  → 후보 샘플링 → 제약 필터 → IK → 모션 플랜 → 실행 → 새 관측
```

## 핵심 인사이트

1. **VLM은 3D 관계에는 약하지만 2D 점 지정은 잘한다.** 그래서 2D로 그라운딩하고, 추적과 깊이로 3D를 얻는다 (§3).
2. **최소 프리미티브 집합**: "그리퍼–물체 관계 설정"과 "쥔 물체–다른 물체 관계 설정" 두 단계면 충분하다. 완전성 증명을 제시했다 (§4, Prop. 1–2). 다만 존재성 증명일 뿐이고 IK 실행 가능성은 보장하지 않는다.
3. **로봇 데이터 양이 일반화와 비례하지 않는다.** 100개 물체 집기 실험: RoboHarness 68–86/100(로봇 데이터 0시간), Faster-WAM 61/100(약 3.86시간) (§5.2)

## 주요 결과

| 설정 | 모델 | 수치 | 출처 |
|---|---|---|---|
| BEHAVIOR 2025, 10개 태스크 | RoboHarness + Qwen3.8-Flash-Next | 44.54% | Table 3, 5 |
| 같은 조건 | G0.5 / RLC(1위) / Comet(2위) / π0.5 | 34.84 / 31.64 / 28.86 / 28.08 | Table 3 |

## Long-horizon 관점

- **기여**: LLM이 계획을 세우고, 기하 제약 프리미티브와 사람이 쓴 절차 프롬프트로 장기 가정 태스크를 수행한다.
- **한계** (§6): 계획이 임바디먼트에 그라운딩되지 않아서 물체를 넘어뜨리거나, 로봇이 넘어지거나, 끼어서 멈춘다.
- **공정성 문제**
  - 태스크별 절차 프롬프트를 사람이 작성했는데, 기준선들이 같은 정보를 받았는지 명시가 없다.
  - 리더보드 엔트리와 평가 인스턴스가 다를 수 있다.
  - 인스턴스가 5개뿐이고 신뢰구간이 없다.
- **ablation 없음**: 추적기, 제약 모드, 절차 프롬프트 각각의 기여를 측정하지 않았다.

## 메모

- "2D 점 지정 + 추적 + 깊이 역투영"은 JustRUA의 좌표 계산, K1의 툴로서의 인지와 같은 계열이다. **장면 기하를 LLM 바깥의 결정론적 코드로 계산한다**는 공통 패턴이다.
- 태스크별 사람 프롬프트에 의존하는 점은 우리 프레임워크의 "효과적" 기준(일반성)과 충돌한다. 비교 실험에서는 통제해야 할 변수다.
