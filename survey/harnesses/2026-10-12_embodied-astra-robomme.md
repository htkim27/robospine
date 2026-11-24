# Frontier VLM on RoboMME (Embodied Astra)

| 항목 | 내용 |
|---|---|
| 제목 | Can a Frontier VLM Serve as a Robot Policy for Memory-Dependent Manipulation? |
| 저자 / 기관 | Jack B. Jedlicki, Amish Sethi, Heng Yang / Harvard Computational Robotics Group |
| 날짜 | v1: 2026-10-12, v2: 2026-10-16 |
| 링크 | arXiv: [2610.17350](https://arxiv.org/abs/2610.17350) / 프로젝트: [embodied-astra.github.io](https://embodied-astra.github.io) / 코드: [jackbjed/embodied-astra-robomme](https://github.com/jackbjed/embodied-astra-robomme) (MIT) |
| Tier | **core** |
| 제어 모델 / 런타임 | **GPT-6 Astra** (Responses API, `previous_response_id`로 대화 연결). 로그상 effort medium, temperature 1. 자체 하네스 (단일 Python 스크립트) |
| 평가 프로토콜 | **제로샷**. RoboMME 16개 태스크 × 50 = 800 에피소드, 고정 seed, 1회 실행. 테스트 분할에서 개발한 부분이 있음 (§7 공개) |
| 축 | memory, verify, action |
| 검증 상태 | **full** (HTML 본문과 부록 A–B 원문. 코드: `harness/astra_waypoint_eval_v3.py` 전체, `config.json`, 결과 1건) |

## TL;DR

- **베팅**: "메모리 하네스를 따로 만들지 말고 **에피소드 전체를 컨텍스트에 그대로** 둔다. 행동은 웨이포인트 하나, 판단은 모델에게." 요약도, 이미지 삭제도 없다.
- **입증된 것**: 이 최소 하네스로 RoboMME **92.1%** (737/800), 사람(90.5)과 3단 시스템(Astra + VLA + 모니터, 79.1)보다 높다. 좌우 방향 한 줄 메모가 SwingXtimes를 0/50 → 50/50으로 바꿨다 (A).
- **입증 안 된 것**: "전체 컨텍스트가 메모리"라는 핵심 주장. 컨텍스트 길이나 이미지 수 ablation이 없다. 실패의 1위는 **이른 완료 선언**(63건 중 25건)이다.

## 1. 하네스 카드

| 축 | 선택 | 한 줄 |
|---|---|---|
| 제어 구조 | 단일 에이전트 | API 직접 호출, 도구 호출 없이 JSON 텍스트 출력 |
| 행동 인터페이스 | 원시 EEF (절대, 월드 좌표) | `{"waypoint": [x, y, z, roll, pitch, yaw], "gripper": -1/0/1}` |
| 실행 단위 | 단일 호출 (웨이포인트 1개) | RoboMME 모션 플래너 (screw → RRT* 대체) |
| 인지 / 기하 | 기하 주입 (카메라 파라미터, 깊이 없음) | 내부 / 외부 파라미터를 주고 픽셀 → 월드 변환은 모델이 |
| 진행 검증 | 없음 (모델 판단) | `"waypoint": null`이면 완료 선언 |
| 메모리 / 컨텍스트 | **전체 유지** | 요약, 삭제 없음. 이미지 중앙값 148장, 최대 518장 |
| 동시성 | 순차 | |
| 복구 | 모델 재결정 | |
| 안전 | 최소 | 하네스 수준 안전 검사 없음 |
| 하위 정책 | 없음 | |
| 연습 / 적응 | 제로샷 | |

## 2. 핵심 설계 결정

증거 등급: **A** = 같은 모델에서 한 요소만 바꾼 비교 / **B** = 같은 모델이지만 여러 요소가 함께 바뀌었거나 표본이 매우 적음 / **C** = 모델이나 다른 조건이 함께 달라 분리 불가 / **D** = 비교 실험 없음

### D1. 에피소드 전체를 컨텍스트에 그대로 둔다

- **문제**: 메모리 의존 태스크(몇 번 했는지, 가려진 물체가 어디 있는지)를 풀어야 한다.
- **설계**: 고정 전면 카메라(256×256)를 stride 3(0.15초마다)과 최신 프레임으로, 손목 카메라는 현재 프레임만. "nothing is summarized or dropped." 최종 요청 입력 중앙값 16.5k 토큰, 최대 49.9k
- **증거**: 비교 없음 (D). 저자: "Our experiments do not separate these channels" (영상 기록, 자기 설명, 행동 기록)
- **판정**: 미입증. 결과는 강하지만 무엇이 효과를 내는지 분리되지 않았다.

### D2. 행동은 웨이포인트 하나, 실행은 플래너

- **설계**: 모델은 6차원 절대 자세와 그리퍼 명령만 낸다. 현재와 같은 웨이포인트는 실패하므로 그리퍼만 바꾸려면 2 mm 이상 움직여야 한다. 상한: 1,300 제어 스텝, 호출 150회(최대 31회 사용), 연속 무동작 3회
- **증거**: 오라클 플래너 설정(같은 Astra, 별도 실험)에서는 77.8 → 설명 / 그리퍼 수정 후 92.3. 실행기, 프레임 밀도, 손목 카메라가 함께 달라 직접 비교 불가 (§6, C)
- **판정**: 미입증

### D3. 완료 판단을 모델에게 맡긴다

- **설계**: `"waypoint": null` = 완료 선언. 환경이 성공으로 판정하기 전에 선언하면 실패
- **증거**: 실패 63건 중 **이른 완료 25건** (MoveCube 23), StopCube 의도치 않은 접촉 12, 늦은 누르기 11, 모션 플래닝 5 (§5, App A)
- **판정**: 이 하네스의 가장 큰 약점이 드러났다. 패턴 6(확인 안 된 완료)의 핵심 근거다.

### D4. 좌표계 규약을 한 줄로 알려 준다

- **설계**: 최종 실행의 프롬프트 변형 `lr_note`: "the robot's left is +y and its right is -y."
- **증거**: SwingXtimes **0/50 → 50/50**. 나머지 15개 태스크는 750 에피소드 중 37개가 달라짐 (+13 / −24, p = 0.10) (§7, A)
- **판정**: **입증됨.** 좌표계 규약 한 줄이 태스크 하나를 통째로 바꾼다.

## 3. 한눈에 보는 흐름

```mermaid
flowchart TB
    SYS["system prompt<br/>'choosing end-effector waypoints'<br/>좌표계 · 그리퍼 규약 · lr_note"]
    FIRST["첫 메시지<br/>Task goal + 지금까지의 영상"]

    subgraph CTX["Responses API 대화 (previous_response_id)"]
        H["전체 기록 유지<br/>전면 프레임 stride 3 + 손목 현재<br/>상태 JSON (TCP, 손가락, K, 외부 파라미터)"]
        OUT{"JSON 출력"}
        H --> OUT
    end

    PLAN["RoboMME 모션 플래너<br/>screw → RRT*"]
    NOOP["무동작<br/>'the robot did not move'"]
    DONE{"waypoint = null<br/>(완료 선언)"}
    ENV{"환경 성공 판정"}

    SYS --> H
    FIRST --> H
    OUT -- "waypoint + gripper" --> PLAN
    PLAN -- "그동안 기록된 프레임 + 상태" --> H
    OUT -- "같은 자세 / 무효" --> NOOP --> H
    OUT --> DONE
    DONE --> ENV
    ENV -- "성공 전 선언 = 실패" --> FAIL(["실패"])
    PLAN --> ENV
```

## 4. 벤치마크 성과

| 설정 | 모델 | 벤치마크 | 수치 | 출처 |
|---|---|---|---|---|
| **웨이포인트 하네스** | GPT-6 Astra | RoboMME 800 | **92.1%** (737/800, 95% [90.1, 93.8]). 16개 중 13개에서 사람보다 높음 | §4 |
| 비교 | 사람 (오라클 스킬 인터페이스) | 같음 | 90.5 | Table 1 |
| 비교 | 3단 시스템 (Astra + VLA + 모니터) | 같음 (1회) | 79.1 | Table 1 |
| 비교 | PonderPounce-9B (리더보드) | 같음 | 60.8 | Table 1 |
| 오라클 플래너 설정 | Astra 기본 → +설명·그리퍼 | 같음 (별도 프로토콜) | 77.8 → 92.3. GPT-4o 30.8 → 31.9 | Table 3–5 |
| 비용 | | 800 에피소드 | 총 $309, 에피소드당 $0.39, 호출 7,563회 (평균 9.5), 호출당 18.3초 | §4 |

- 낮은 태스크: StopCube 54, MoveCube 54

## 5. 우리 하네스로 가져갈 것

| 후보 | 구분 | 근거 | 다음 행동 |
|---|---|---|---|
| 완료 선언은 하네스가 검증 (이른 완료 차단) | **코어** (verify) | 실패 분석 (D3) | Reins `done` 거부, Gamma 감사와 결합 |
| 좌표계 규약을 프롬프트에 명시 (좌우 축 등) | 코어 | A (D4) | |
| 전체 컨텍스트 유지 | 코어 후보 (memory M1) | D (D1) | 길이 / 이미지 수 ablation은 우리 실험 |
| "제자리 웨이포인트 금지" 같은 명시적 무동작 규칙 | 코어 | D | 무동작 응답 문구 포함 |

## 6. 주의

1. 테스트 분할에서 개발했다 (프레임 밀도, 인터페이스 메모, 두 테스트 에피소드로 파일럿). 저자가 공개함
2. 1회 실행. 다른 모델은 이 하네스에서 평가하지 않았다.
3. 오라클 플래너 비교(77.8 vs 92.1)는 실행기, 프레임 밀도, 손목 카메라가 함께 다르다.
4. API 날짜 스냅샷 없음. 비용은 가정 가격 기준
5. 논문은 MoveCube 실패 23건 모두 마지막 그리퍼 명령이 "닫기"라고 하지만, 결과 파일 1건(ep3)은 0이다.

---

# 부록: 상세 명세

## A. 시스템 프롬프트 핵심 (코드 `SYSTEM`)

- "You control a simulated Franka Panda robot arm on a table, by choosing end-effector waypoints."
- "A waypoint identical to the current TCP pose also fails: to only open or close the gripper, move the TCP by at least 2 mm"
- "If you believe the task is complete, answer with "waypoint": null."
- "the simulation runs at 20 control steps per second, and time passes only while the robot executes a motion."
- 좌표: 월드 m, 라디안. 베이스 (−0.615, 0, 0)에서 +x를 향함. 아래를 향한 자세 roll = −3.1416, pitch = 0. 손가락 완전 열림 0.04 m

## B. 입력과 응답

- 상태 JSON: `tcp_pose_xyz_rpy`, `finger_positions_m`, `elapsed_control_steps`, 손목 / 전면 K와 외부 파라미터. 깊이, 물체 자세, 오라클 서브골 없음
- 모션 후: "Frames recorded during that motion" + 프레임 + 손목 + 상태
- 무동작: "...the robot did not move and no time passed, so the scene is unchanged. Choose the next action."
- 파싱: 코드 펜스 제거 후 첫 `{`부터 마지막 `}`. 파싱 불가나 무효 응답은 실패로 종료

## C. 미확인

- `exchange.jsonl`의 실제 effort 기록
