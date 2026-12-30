# Survey watch log

## 2026-12-30
- modes: refresh, citations, ecosystem, trend
- refresh: 아카이브 논문의 새 arXiv 버전 없음. 레포 활동(커밋 제목 기준): HexaShell은 RoboColiseum 스킬 노트 수정, PyRUA-Lean은 README만, x-as-policies는 통계 / 캐시 버그 수정, OpenRUA v0.36.0. 아카이브 수치에 영향 없음
- candidates: 전체 검토 권장 14건 · 스크리닝 31건 · Context 18건 · 미검증 9건
- ecosystem: 8개 항목, 트렌드 2개 추가. 핵심: 장치 단위 안전 한계의 표준화
- trend: 첫 전체 훑기. archive 919건 (2026-11-25 이후 로봇 도메인 957건 중 38건은 이미 서베이에 있음) + live 54건 · 양쪽 공통 19건, watch만 77건, trend만 1,031건 · 실패한 소스 없음
- trend-cursor: 2026-12-28-am
- 읽은 범위: arXiv 959편의 초록을 받아 **패턴으로 거름** (프런티어 모델 + 하네스 용어 111편, 모델명 없이 하네스 용어만 있는 약 150편은 제목 확인). 초록을 직접 읽은 것은 약 90편, 본문의 비교 / ablation 문단까지 본 것은 21편. **나머지는 읽고 버린 것이 아니라 읽지 않은 것**이다. 후보에 넣지 않은 것 중에는 학습된 오픈 모델 에이전트(RUA-R1, Fast-RUA, AuroRUA, η0 등)가 많다
- 스크립트: `survey-trend` 스킬 신규 (`trend_pool.py`). `survey_watch.py`는 trend만 돌린 기록을 자기 실행으로 세지 않도록 수정. GitHub 비인증 한도에 걸려 refresh와 awesome 비교는 인증 토큰으로 다시 실행
- trend 2차 (하네스 검색어): `live --since 2026-11-25` 529편 수집, 서베이에 없는 391편 중 **1차에서 본 적 없는 190편**. 초록을 읽은 것 86편, 본문의 비교 / ablation 문단까지 본 것 25편, 나머지 104편은 제목과 패턴 확인만. 전체 검토 권장 15건 · 스크리닝 28건 · Context 20건 추가. 실패한 소스 없음
- 스크립트 2차: `survey-trend`의 기본 범위를 로보틱스 전체에서 하네스로 바꿈 (`--wide`로 이전 범위). 커서는 그대로
- follow-ups: 상위(ORA, TERN, 3DWorld-Nav, RUA-RSI, ActBridge)를 `survey-triage`로. axis-safety에 RoboNCAP, 2612.45801 추가. VLMotion은 원고 미완성이라 새 버전 확인. CRANE은 모델명 확인. Awesome-Robot-Use-Agent 목록은 아직 훑지 않음

## 2026-12-28
- modes: refresh, citations, ecosystem
- refresh: **HexaShell v4 (12-17)**: 헤드라인 교체. RoboDojo 스킬 결과(69.92 → 85.00, Long 54.6 → 82.9)가 빠지고, 스킬 없는 에이전트 트랙 34개 태스크 결과(Astra 74.0, GPT-6.3 Astra 93.2)로 바뀜. 인지 ablation 신규 (기하 / 카메라 제거 67.8 → 41.8, SAM 3만 제거 62.8). `harnesses/2026-10-16_hexashell.md`, `README.md` (표, insight 1 / 4 / 6), `synthesis.md`, `axis-memory.md`에 반영. **RoboProbe v3 (12-10)**: 수치 변화 없음. **2AM v3 (11-30)**: 메모리 ablation 추가 → 재검토 대상. **RoboHarness(Qu) v3 (11-29)**: 사실상 새 논문이지만 Astra 하네스 ablation이 없어 격하 유지. **HomeBody 논문 공개** (2612.36163). Astranomy 논문은 아직 없음. 레포: Embo-Harness 코드 공개 (12-14), HexaShell 1.6, PyRUA-Lean CLI 0.1.0 (비교 스크립트 수정은 입력 파싱 버그라 논문 수치와 무관), OpenRUA v0.33.4 / ICLR 2027 채택. 나머지는 버그 수정과 문서
- candidates: 전체 검토 권장 15건 · 스크리닝 24건 · Context 15건 · 미검증 12건. 인용 295건 + awesome 리스트에서 arXiv 논문 380편을 모았고, 약 200편은 초록(주로 결과 부분)을, 상위 약 25편은 본문의 ablation 문단까지 읽음. **나머지 약 180편은 제목만 보고 넘김** (대부분 VLA / WAM 학습, 휴머노이드 제어, 벤치마크로 보임)
- ecosystem: 11개 항목, 트렌드 4개 추가. 핵심: RoboDojo 규칙 강화, 실시간 / 전이중 제어
- 스크립트: OpenAlex가 키 없는 커서 페이징을 막아 인용이 200건에서 잘렸다. `page=` 방식으로 바꿔 295건 전부 수집
- follow-ups: 전체 검토 권장 상위(Robo-Pi, LongRua-Mech, GroundedRUA, X-Harness, RUIBench)를 `survey-triage`로. 안전 축은 RAC-Nav + Context의 안전 논문 6편. RoboDojo 리더보드와 규칙 페이지는 JS 렌더링이라 여전히 자동 조회 실패. OpenAlex 미색인 시드: 2610.12793. Awesome-Agentic-Robots 신규 항목은 arXiv ID가 있는 것만 처리

## 2026-11-25
- modes: refresh, citations, ecosystem (첫 실행, 기간 전체)
- refresh: **K1 v2 (2026-11-24)**: 헤드라인 변경. 짝지은 비교가 18건에서 60건으로 늘어남. Astra 61.1 → 88.9 (p=0.125)가 63.3 → 93.3 (p≈1.2×10⁻⁴)으로, Gemini 16.7 → 71.7. 도구별 제거 ablation, 완료 피드백 상호작용, 실물 Piper 1/9 vs 8/9, 실행 시간 표 신규. `harnesses/2026-09-24_k1.md`, `synthesis.md` 패턴 2 / 5, `README.md` 표 갱신 (README 전용이던 +55p / +30p가 논문 수치가 됨). axis-memory의 K / N 수치는 v2와 같아서 변경 없음. **AMP1 v4**: 본문 수치 변화 없음 (저자 순서 변경, 인용 1개 추가). S7 / Table S3 원문 확인으로 비용 수치를 "요약"에서 원문으로 바꿈. 60,000바이트 작업 공간 상한은 논문이 아니라 코드 docs 출처라고 표시. 레포: uni-robot-agent v0.2.0 (Clean 모드 4개 도구, 관측 창), RoboLab v0.3.3 (Orchestrated Cosmos + Astra 정책 추가), K1 README 결과 갱신 (v2와 일치). 나머지는 README / 링크 수정뿐
- candidates: 전체 검토 권장 11건 (Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook, ACAP, Tripwire, ForceHarness, RobotUse, Controlled Study 2611.09030, MIP 2607.26148) → 새 섹션 · 스크리닝 13건 · Context 5행 · 미검증 10건. 인용 170건 + awesome 리스트 신규 약 90줄 중 **제목으로 25건만 골라 초록 / HTML 앞부분을 읽음**. 나머지는 미스크리닝 (대부분 VLA 학습, RSI, 내비게이션, 벤치마크로 보임). OpenAlex 미색인 시드: 2610.12793
- ecosystem: 18개 항목, `survey/ecosystem.md` 생성. 핵심 트렌드: 실행 전 MuJoCo 검사 MCP 서버, 런타임 제품화, RoboDojo 변형 확산
- triage (2026-11-25, survey-triage): **격상 5건** — Embo-Harness (core, A: 한 요소씩 레시피 ablation, 표본 내 선택 주의) · PyRUA-Lean (core, B: 셀 vs 도구 호출 700건 + A: 이미지 정책) · LEASH (core, B: 정책 + 게이트 묶음, 게이트 모델 미상) · Auriga (core, A: 50회 ablation, 같은 태스크에서 개발) · LogLook (core, A: 메모리만 교체, 비용 효과만). design-notes.md 생성, 11행 (safety 4, concur 2, verify 2, memory 1, eval 2)
- follow-ups: 전체 검토 권장 상위 5건 (Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook)은 `survey-triage`로 처리. RoboDojo 리더보드는 JS 렌더링이라 자동 조회 실패 (브라우저로 확인 필요). 최근 2주 arXiv / WebSearch 보완 검색은 이번에 생략 (awesome 리스트가 11-16 ~ 11-23 항목을 커버). 미스크리닝 인용 약 145건은 다음 실행에서 우선순위를 정해 계속
