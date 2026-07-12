# 루프 상태 (매 회차 마지막에 갱신 — 다음 회차의 유일한 인수인계 통로)

PHASE: CROSSCHECK
CROSSCHECK_ROUND: 1
REVIEW_ROUND: 0

NEXT_TASK: 재검증(라운드 2) — audit-c1의 C1~C11이 전부 처리(체크)되었음. verifier 역할로
반영 여부만 빠르게 확인하라 (핵심: C1 태그 강등 11곳, C2 P4 재서술, C3 ReCoVLA/SARM/LRM 구분
추가). 새 웹 검증은 불필요 — 파일 대조만. 판정 후 CROSSCHECK_ROUND ≥ 2이므로 규칙에 따라
잔여 이슈가 있어도 태그만 남기고 PHASE: WRITE로 전진하라.

## 인간 지시 (2026-07-12, 우선 적용)

- **마감 15:30** — WRITE 페이즈에서는 "한 회차 = 한 섹션" 규칙 대신 **회차당 2~3섹션 배칭 허용**.
  단 분량 예산(WRITING_RULES)과 인용 규칙은 그대로 준수.
- **논문 저자 표기 = "NuRiLab"** (WRITING_RULES에도 반영됨).

LAST_ITERATION: 세션 직접 수행 (PATCH) — audit-c1의 중요 3건(C1 태그 문법 11곳 강등, C2 P4
과대 귀속 분리, C3 ReCoVLA·SARM·LRM 구분 추가)과 사소 8건(C4 S06 v2 개명, C5 저자 보강,
C6 S18 유형, C7 정지표지 단일출처 분리, C8 PID/50:50 명확화, C9 S47 등록·승격, C10 S42/S09
구분 정밀화, C11 H2·H3 임계값) 전건 반영. audit-c1 체크박스 전부 [x].

## 인수인계 메모

- (세션/PATCH) 논문 인용 시 태그 의미: [단일출처-S##, 원문 확인]은 "원문 대조는 됐으나 독립
  출처 1개" — WRITE에서 [단일출처]는 본문에 그 한계를 명시하고 쓸 것 (WRITING_RULES 준수).
- (세션) 최위험 경쟁작 = S42. 구분 문구: "샘플 수준 교정 재주입(점수 최대화) vs 시나리오 수준
  클래스 쿼터 + cost/제약 구조 적응(제약 만족)".
- (세션) CoIRL-AD 수치: "≈18% 순수 충돌률 감소(0.22%→0.18% vs LAW)" [단일출처-S01]. 27%는
  L2 가중 지표 — 혼용 금지.
- (iter 2) [S04] FARL 73.1%는 IR failures 기준, 도메인 manipulation [단일출처-S04].
- (iter 2) [S08] ReCouPLe는 프레임워크명 — 논문 제목은 "Causally Robust Reward Learning from
  Reason-Augmented Preference Feedback".
- (iter 1) [S03] 실제 제목 "Position: Good Embodied Reward Models Need Bad Behavior Data".
- (iter 1) [S02] FTC는 arXiv 미발견 — ICML 포스터 페이지가 유일 서지 근거.
