# 루프 상태 (매 회차 마지막에 갱신 — 다음 회차의 유일한 인수인계 통로)

PHASE: WRITE
CROSSCHECK_ROUND: 2
REVIEW_ROUND: 0

NEXT_TASK: WRITE 계속 — writer 역할로 paper/DRAFT.md의 **III. Problem Formulation(≤500w)
+ IV. Proposed Hypothesis & Method(≤800w) + V. Experimental Design(≤700w)** 작성 (2~3섹션
배칭, 마감 15:30). 재료: PROBLEMS P1~P4(라벨 정확히 대응, Intro에 이미 P1~P4 언급됨),
HYPOTHESES H1(주)·H2·H3(ablation — 반증 조건 그대로 옮길 것), findings q2(taxonomy 후보
k=5~8)·q3(λ_c/d_c 메커니즘·유계 적응). V는 WRITING_RULES 규칙 6(환경/지표 정의/베이스라인
4종/예상 결과/반증 조건) 필수. **S30 인용 시 train/test 맵 분리까지만 — 50/50 수치 금지 (R1)**.
단일출처 수치는 본문 † 규약(Intro 하단 각주 정의됨) 재사용. 남은 회차: VI+VII → Word Count
갱신 → REVIEW_ROUND +1, PHASE: REVIEW.

## 인간 지시 (2026-07-12, 우선 적용)

- **마감 15:30** — WRITE 페이즈에서는 "한 회차 = 한 섹션" 규칙 대신 **회차당 2~3섹션 배칭 허용**.
  단 분량 예산(WRITING_RULES)과 인용 규칙은 그대로 준수.
- **논문 저자 표기 = "NuRiLab"** (WRITING_RULES에도 반영됨).

LAST_ITERATION: WRITE 1회차 — paper/DRAFT.md 생성, Title+Abstract(143/150w) +
I. Introduction(633/650w) + II. Related Work(547/550w) 작성. 반영 사항: 포지셔닝 표 11행
전부 Related Work 5문단에 배치(FARL 구분 의무 이행), P1~P4·H1~H3 라벨 본문 명시,
단일출처 주장 † 각주 규약 도입(Intro 하단 정의), R1(50/50 미사용)·R2("12 search queries
across two independent literature sweeps" 서술) 준수, S03·S06 v2·S08 실제 제목으로
References 등재(인용 소스 31건, 서지 미확정 항목 ‡ 표기). III~VII 미작성 플레이스홀더.

## 인수인계 메모

- (audit-c2/WRITE 필수) ① [단일출처-S##] 인용은 본문에 한계 명시. ② S30 인용 시 "train/test
  맵 분리"까지만 — **50/50 수치 금지** (R1). ③ TOPICS.md의 "[검증됨-갭분석]" 표현을 논문에
  옮기지 말 것 — "12종 검색어 갭분석" 서술 사용 (R2). ④ 잔여 이슈는 R1·R2 두 건뿐, 전부 사소.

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
