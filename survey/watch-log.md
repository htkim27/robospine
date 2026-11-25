# Survey watch log

## 2026-11-25
- modes: refresh, citations, ecosystem (첫 실행, 기간 전체)
- refresh: **K1 v2 (2026-11-24)**: 헤드라인 변경. 짝지은 비교가 18건에서 60건으로 늘어남. Astra 61.1 → 88.9 (p=0.125)가 63.3 → 93.3 (p≈1.2×10⁻⁴)으로, Gemini 16.7 → 71.7. 도구별 제거 ablation, 완료 피드백 상호작용, 실물 Piper 1/9 vs 8/9, 실행 시간 표 신규. `harnesses/2026-09-24_k1.md`, `synthesis.md` 패턴 2 / 5, `README.md` 표 갱신 (README 전용이던 +55p / +30p가 논문 수치가 됨). axis-memory의 K / N 수치는 v2와 같아서 변경 없음. **AMP1 v4**: 본문 수치 변화 없음 (저자 순서 변경, 인용 1개 추가). S7 / Table S3 원문 확인으로 비용 수치를 "요약"에서 원문으로 바꿈. 60,000바이트 작업 공간 상한은 논문이 아니라 코드 docs 출처라고 표시. 레포: uni-robot-agent v0.2.0 (Clean 모드 4개 도구, 관측 창), RoboLab v0.3.3 (Orchestrated Cosmos + Astra 정책 추가), K1 README 결과 갱신 (v2와 일치). 나머지는 README / 링크 수정뿐
- candidates: 전체 검토 권장 11건 (Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook, ACAP, Tripwire, ForceHarness, RobotUse, Controlled Study 2611.09030, MIP 2607.26148) → 새 섹션 · 스크리닝 13건 · Context 5행 · 미검증 10건. 인용 170건 + awesome 리스트 신규 약 90줄 중 **제목으로 25건만 골라 초록 / HTML 앞부분을 읽음**. 나머지는 미스크리닝 (대부분 VLA 학습, RSI, 내비게이션, 벤치마크로 보임). OpenAlex 미색인 시드: 2610.12793
- ecosystem: 18개 항목, `survey/ecosystem.md` 생성. 핵심 트렌드: 실행 전 MuJoCo 검사 MCP 서버, 런타임 제품화, RoboDojo 변형 확산
- triage (2026-11-25, survey-triage): **격상 5건** — Embo-Harness (core, A: 한 요소씩 레시피 ablation, 표본 내 선택 주의) · PyRUA-Lean (core, B: 셀 vs 도구 호출 700건 + A: 이미지 정책) · LEASH (core, B: 정책 + 게이트 묶음, 게이트 모델 미상) · Auriga (core, A: 50회 ablation, 같은 태스크에서 개발) · LogLook (core, A: 메모리만 교체, 비용 효과만). design-notes.md 생성, 11행 (safety 4, concur 2, verify 2, memory 1, eval 2)
- follow-ups: 전체 검토 권장 상위 5건 (Embo-Harness, PyRUA-Lean, LEASH, Auriga, LogLook)은 `survey-triage`로 처리. RoboDojo 리더보드는 JS 렌더링이라 자동 조회 실패 (브라우저로 확인 필요). 최근 2주 arXiv / WebSearch 보완 검색은 이번에 생략 (awesome 리스트가 11-16 ~ 11-23 항목을 커버). 미스크리닝 인용 약 145건은 다음 실행에서 우선순위를 정해 계속
