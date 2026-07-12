# 루프 상태 (매 회차 마지막에 갱신 — 다음 회차의 유일한 인수인계 통로)

PHASE: WRITE
CROSSCHECK_ROUND: 2
REVIEW_ROUND: 0

NEXT_TASK: WRITE 시작 — writer 역할(harness/agents/writer.md + WRITING_RULES.md)로
paper/DRAFT.md 작성. 인간 지시에 따라 회차당 2~3섹션 배칭 허용(마감 15:30): 1회차에
Abstract + Introduction + Related Work 권장. 조건: TOPIC.md(주제·포지셔닝 표 12행 전부
related work에 반영), HYPOTHESES.md H1(주 기여)·H2·H3(ablation), findings q1~q3.
인용 주의사항은 audit-c2 §3 하단 4항목(단일출처 한계 명시 / 50/50 금지 / CoIRL-AD ≈18% /
S06 v2·S03·S08 실제 제목) 준수. 저자 표기 "NuRiLab".

## 인간 지시 (2026-07-12, 우선 적용)

- **마감 15:30** — WRITE 페이즈에서는 "한 회차 = 한 섹션" 규칙 대신 **회차당 2~3섹션 배칭 허용**.
  단 분량 예산(WRITING_RULES)과 인용 규칙은 그대로 준수.
- **논문 저자 표기 = "NuRiLab"** (WRITING_RULES에도 반영됨).

LAST_ITERATION: CROSSCHECK 라운드 2 (재검증) — audit-c2 작성. C1~C11 반영 파일 대조:
중요 3/3 완료, 사소 7/8 완료, C8 부분 반영(SOURCES S30 행 "50/50" 무단서 잔존 → R1
[미해결-감사지적]) + 신규 사소 R2(TOPICS.md L25 "[검증됨-갭분석]" 문법 밖 — 내부 문서라
저위험). 판정 **PASS** (치명 0/중요 0). CROSSCHECK 종료, PHASE: WRITE 전진.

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
