# Astranomy (NVIDIA SRL)

| 항목 | 내용 |
|---|---|
| 제목 | Astranomy: An empirical study of GPT-6 Astra as a native robot policy |
| 저자 / 기관 | Jenai Xuning Yang, Ashna Khetan, Shun Zhang / NVIDIA Seattle Robotics Lab |
| 날짜 | 2026-10-14 (CoRL 2026 LBR 페이지, arXiv는 "coming soon") |
| 링크 | 프로젝트: [astranomy](https://research.nvidia.com/labs/srl/projects/astranomy/) / 코드: [NVlabs/RoboLab policies/ai_native](https://github.com/NVlabs/RoboLab/tree/main/policies/ai_native) |
| 구분 | study |
| Tier / 축 | **core** / action, exec, memory, subpolicy, cost |
| 검증 상태 | **full*** (페이지 168k자 중 160k자를 원문으로 읽음: §1–3.4와 Table A1–A9, Table 2–3. 나머지 §4.2 토큰 비용, §5–7은 도구 한계로 읽지 못함) |

## 한 줄 요약

GPT-6 Astra(medium effort)를 RoboLab-120에서 세 가지 정책 형태로 비교했다.
- **Direct**: 호출당 목표 여러 개, 관측 3개
- **Agentic**: Codex 영속 세션
- **Orchestrated**: Astra가 Cosmos3-Nano의 15스텝 청크를 검토

행동 공간, 프롬프트 기하, 컨텍스트, 비용과 지연 시간도 ablation했다.

## 아키텍처 (원문 확인)

- 행동: `[x, y, z, qw, qx, qy, qz, gripper]`. DROID 로봇 기준 좌표계에서 Robotiq base_link의 절대 자세
- 검증 한계가 두 가지로 적혀 있다.
  - 확장 인터페이스: 목표가 측정 자세에서 0.05 m, 0.35 rad 이내
  - 기본 프롬프트: 행당 0.02 m, 0.1 rad
- IK: damped least-squares. 위치 오차 0.02 m, 회전 0.1 rad, 관절 증분 0.05 rad/스텝으로 제한. 15 Hz. **추론하는 동안 시뮬레이터가 멈춘다.**
- 카메라: 왼쪽 어깨, 오른쪽 어깨, 손목. 각 384×216. 정규화된 내부 파라미터를 제공한다.
- 히스토리 (Table 2)
  - Direct: 관측 3개(t−14, t−7, t), 영속 대화 없음
  - Agentic: 텍스트와 이미지 전체 히스토리
  - Orchestrated: 제한된 메모리
- 기본 설정에서 선택 도구(shell, 계산, 이미지 검사)는 꺼져 있다. medium effort, 호출당 최대 8,192 토큰
- 표본: RoboLab-120은 태스크당 5 에피소드(시드 0–4). 30개 태스크 ablation은 조건당 150 에피소드

## 핵심 결과 (원문 확인)

| 비교 | 수치 | 출처 |
|---|---|---|
| RoboLab-120 | Direct EEF **66.3** / 관절 50.2 / B-스플라인 38.8 / **Agentic 74.8** (점수 83.6) / Orchestrated 66.5 / Cosmos3 단독 36.8 / π0.5 28.0. Agentic은 Lakeside(51.0)보다 +23.8p | Table A1, Fig 2 |
| 비용 | Direct 160k 토큰 / $1.96 / Agentic **30.9M / $36.40** / Orchestrated 11.0M / $17.72 (Fig 2는 "성공 에피소드당", 요약문은 "에피소드당"으로 적혀 있음) | Fig 2, Key takeaways |
| 지연 시간 | Direct EEF 18.56 s/호출 / 관절 20.19 / B-스플라인 21.68 / Agentic 13.37 / Orchestrated 11.50 + Cosmos 2.74. **추론이 전체 실행 시간의 94.9–97.8%** (평균 97.0%) | Table 3, §4.1 |
| 행동 공간 (30개 태스크) | Direct: EEF 절대 72.7 / EEF delta 66.0 / EEF 상대 64.7 / 관절 절대 48.7 / B-스플라인 37.3. Agentic: EEF 86.0 / 관절 84.0 | §3.1.1, Table A2 |
| 청크 길이 | 3–15 스텝 72.7% (호출 45.84회) vs 16–32 스텝 66.7% (17.45회): 호출 62% 감소, −6p | Fig 7 |
| 프롬프트에 기하 정보 (Direct) | 기본 19.3 → +그리퍼 35.3 → +카메라 62.7 → 둘 다 72.7. Agentic은 83.3 → 86.0 | §3.1.2, Table A3 |
| 관측 히스토리 (Direct) | 현재 프레임만 49.3 / 3프레임(기본) 72.7 / 더 긴 간격 70.0–70.7 | Table A4 |
| **컨텍스트 정책 (Agentic, 23개 태스크)** | 전체 100 (23/23) / **텍스트 전체 + 최근 이미지 95.7 (22/23)** / 텍스트만 87.0 / 최근 텍스트 + 최근 이미지 73.9 / 이미지만 56.5 | Fig 11, Table A4 |
| reasoning effort | xhigh 74.5 vs medium 72.7. 지연 2.6배, 비용 2.2배 | Fig 15 |
| 도구 사용 | 끔 86.0 / 켬 88.0 (에피소드당 19.7회). "도구로 이득을 봤는지 불분명" | Table A7 |
| 명시적 계획 지시 | 명시 86.0 / 지시 없음 90.0 / 억제 81.0 | Table A8 |
| 확장 인터페이스 | 80.0 → 86.0, McNemar p=0.108 (유의하지 않음, 여러 요소를 묶어서 바꿈) | – |
| 다른 모델 (Direct) | Astra 72.7 / Sol 33.3 / Opus 5.5 25.3 / Luna 2.0 | Table A6 |
| Orchestrated 개입 | 시뮬레이션 스텝의 14.5%, 4,254 블록. 파지 실패 64.4% / 잘못된 목표·계획 20.2% / 배치 11.4% / 운반 3.7% | §3.3, Fig 22 |

## 축 관점

- **action**: 절대 EEF가 관절보다 낫다(Direct 72.7 vs 48.7). EEF 안에서도 절대 > delta > 상대 순서다. JustRUA의 결론과 일치한다.
- **memory**: "텍스트 전체 + 최근 이미지"(95.7)는 전체 히스토리에 근접한다. 반면 "최근 텍스트"만 남기면 크게 떨어진다(73.9). → M1 설계(텍스트 전부, 이미지 제한)의 직접 근거다.
- **percep**: 카메라 기하 정보를 프롬프트에 넣자 Direct가 19.3에서 72.7로 올랐다. 기하 정보가 결정적이다.
- **exec / cost**: 추론이 시간의 97%다. 영속 세션은 +8.5p를 위해 비용이 18.6배다. 긴 청크는 호출을 62% 줄이지만 −6p다.
- **subpolicy**: Orchestrated는 비용이 절반이지만 Agentic보다 낮다. 개입의 2/3는 파지 실패 교정이다.
- 주의
  - 태스크당 5회라 표본이 작다.
  - Direct EEF가 설정마다 66.3 / 72.7 / 86.0으로 다르다.
  - Direct 청크 범위가 1–15와 3–15로 다르게 적혀 있다.
  - xhigh 실험이 Agentic 전용인지 Direct인지 페이지 안에서 상충한다.
