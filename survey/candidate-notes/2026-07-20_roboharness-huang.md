# RoboHarness (Huang 외): 이종 정책 오케스트레이션

| 항목 | 내용 |
|---|---|
| 제목 | RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning |
| 저자 / 기관 | Jinbang Huang 외 9명 / Huawei Noah's Ark Lab, UBC, U Toronto, McGill |
| 날짜 | v1: 2026-07-20, v3: 2026-09-29 |
| 링크 | arXiv: [2607.18060](https://arxiv.org/abs/2607.18060) / 코드: 명시 없음 |
| 구분 | harness (상위 오케스트레이터 + 학습된 하위 정책들) |
| 시기 | precursor. ECCV 2026 Agent in the World 워크숍 Best Paper |
| 검증 상태 | full* (본문 §1–§9는 원문으로 읽음, 부록 A–D와 Table 3–6은 요약만 읽음) |

## 한 줄 요약

VLA, WAM, RL 정책, TAMP 플래너를 호출 가능한 "agentic skill"로 감싸고, 코딩 에이전트(Codex + GPT-5.5)가 서브태스크마다 적합한 정책을 골라 실행한다. 정책이 바뀌는 지점에서는 Memory Bridge가 다음 정책이 성공했던 상태로 로봇을 옮겨준다.

## 대상 태스크 / 벤치마크

- 벤치마크: LIBERO, LIBERO-Plus(교란 7종), LIBERO-LoHo(LIBERO보다 약 4배 긴 horizon), RMBench(메모리 의존 태스크), BEHAVIOR-1K 6개 태스크, 자체 제작한 LIBERO-Complex(10개 클래스 × 500 인스턴스)
- 실물: UR5e, RealSense D435 2대. 구조물 조립 태스크로 태스크당 서브태스크 20–30개, 135회 시행
- long-horizon: 핵심 대상

## 아키텍처

- **에이전트 루프**: 코딩 에이전트(Codex + GPT-5.5)가 태스크를 분해하고 서브태스크마다 정책을 배정한다. 근거로 쓰는 것은 skill 출력, policy card, 실행 로그 H. 추론 호출은 평균 4.6초 (§4, §5, §7)
- **행동 인터페이스**: 공통 행동 표현이 없다. 각 정책이 자기 입출력을 그대로 쓴다 (§4.3)
- **실행 단위**: 서브태스크 하나에 정책 하나를 실행하고, 정책 사이에 bridge 궤적을 넣는다 (§3)
- **인지 (Understanding skills)** (§4.1): 물체 자세 추정의 불확실성, 정책 메모리와의 시각적 유사도와 의미적 유사도, 입력 품질, 상태와 정책의 호환성. 이 값들은 성공 확률을 보정한 추정치가 아니라 "보완적 증거"라고 명시
- **메모리**
  - 정책마다 성공 궤적만 저장하는 episodic bank를 둔다
  - 각 노드: 서브태스크 텍스트, 관측, EEF/관절 상태, 그리퍼 상태, 임베딩
  - 검색: 텍스트 top-K로 거른 뒤 시각 top-K로 다시 거르는 2단계 (§4.2.1)
- **Memory Bridge** (§4.2.2): 다음 정책의 bank에서 앵커를 찾고, 국소 진행도 추정기를 맞춘 뒤, `진행도 − λ·이동비용`을 최대화하는 handoff 상태로 이동한다. 이동 후 관측을 다시 확인하고 다음 정책을 호출한다. 학습이 필요 없다.
- **Evolution skills** (§4.4): 실패가 지속되면 로그를 검색해서 정책, 하네스, policy card를 갱신
- **동시성 / 안전**: 명시 없음
- **하위 정책**: π0.5, Faster-WAM, OpenVLA-OFT(RLinf GRPO), TAMP(PDDLStream). 실물에서는 TAMP와 π0.5만 사용

```
관측 → Understanding skills ─┐
policy cards + 실행 로그 H ──┴→ 코딩 에이전트 → 정책 선택 → 서브태스크 실행 → 로그 기록
                                     │                               └→ Evolution skills
                                     └→ Memory skills: bank 검색 → Memory Bridge → handoff → 다음 정책
```

## 핵심 인사이트

1. **long-horizon에는 능력 매칭과 호환 가능한 handoff가 둘 다 필요하다.** LIBERO-LoHo에서 진행도 98.2%, 성공률 96.0% (RQ3, Fig. 3b)
2. **OOD 강건성이 어떤 단일 정책보다 높다.** LIBERO-Plus 91.9% vs π0.5 85.7% (Table 1)
3. **라우팅이 맥락에 따라 달라진다.** VLA가 강한 상황에서 VLA를 더 많이 호출한다 (Fig. 3a)
4. **Ablation 결과** (Fig. 4, 수치는 원문 텍스트에 없음)
   - understanding skills 제거: 하락폭이 가장 큼
   - Memory Bridge 제거: 부분 진행은 유지되지만 완수율이 떨어짐

## 주요 결과

| 설정 | 벤치마크 | RoboHarness | 비교 대상 | 출처 |
|---|---|---|---|---|
| 교란 강건성 | LIBERO-Plus | 91.9% | π0.5 85.7%, Cosmos-Policy 82.2% | Table 1 |
| long-horizon | LIBERO-LoHo | 진행도 98.2 / 성공 96.0 | H-WM-π0.5 84.9 / 64.8 (요약에서 읽음) | RQ3 |
| 메모리 | RMBench | 77.2% (139/180) | Mem-0 M(1) 52.8 / M(n) 28.5 | Table 2a |
| 모바일 조작 | BEHAVIOR-1K (6개) | SR 0.43 / PS 0.66 | RLC 0.23 / 0.42 | Table 2b |

## Long-horizon 관점

- **기여**: 긴 태스크를 서브태스크로 분해하고, **정책과 정책 사이의 전환 상태(handoff)**를 1급 문제로 다뤘다. 이 관점은 BATON의 transition memory로 이어진다.
- **한계** (§8): 정책 라이브러리가 가진 능력을 넘어설 수 없다. 추론이 실행 시간을 늘린다(실물에서 시행당 +67.4초). 실물의 주요 실패 원인은 timeout
- 불명확한 부분: 실물 시행 설계(135회의 구성), 일부 정책은 벤치마크별로 저자가 직접 파인튜닝함 (§5)

## 메모

- 이 프로젝트 조건(시뮬레이션만, 프런티어 API)에서는 하위 학습 정책들을 준비하는 비용이 크다. 하지만 **"전환 상태 검증"이라는 아이디어**는 하위 정책 없이도 쓸 수 있다.
