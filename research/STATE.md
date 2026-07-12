# 루프 상태 (매 회차 마지막에 갱신 — 다음 회차의 유일한 인수인계 통로)

PHASE: WRITE
CROSSCHECK_ROUND: 2
REVIEW_ROUND: 0

NEXT_TASK: WRITE 마지막 — writer 역할로 paper/DRAFT.md의 **VI. Limitations & Safety
Discussion(≤350w) + VII. Conclusion(≤150w)** 작성 (배칭 허용, 마감 15:30). VI 필수 내용:
① reward hacking 리스크와 방어(WRITING_RULES 규칙 7, 안중현.md §1 — S06 GR·클리핑·게이팅,
H3가 직접 검증함을 연결) ② "시나리오 클래스 ≈ 실패 클래스" 1차 근사의 한계 (findings q2
미해결 의문 — III에서 "Section VI discusses" 예고했으므로 반드시 이행) ③ VLM 온라인 분류
확장은 지연·신뢰성 한계로 범위 외 (HYPOTHESES 폐기 항목, S07·S38) ④ 단일출처(†) 주장 다수·
시뮬레이션 한정 검증 한계. 완료 후: Word Count 실측 갱신(전 섹션 합계) → STATE.md에서
REVIEW_ROUND: 1, PHASE: REVIEW로 전이. 잔여 예산: 총 3,850 중 누계 2,899 — VI+VII 합계
500w 상한이므로 여유 있음.

## 인간 지시 (2026-07-12, 우선 적용)

- **마감 15:30** — WRITE 페이즈에서는 "한 회차 = 한 섹션" 규칙 대신 **회차당 2~3섹션 배칭 허용**.
  단 분량 예산(WRITING_RULES)과 인용 규칙은 그대로 준수.
- **논문 저자 표기 = "NuRiLab"** (WRITING_RULES에도 반영됨).

LAST_ITERATION: WRITE 2회차 — III. Problem Formulation(456/500w) + IV. Proposed
Hypothesis & Method(597/800w) + V. Experimental Design(523/700w) 작성 (인간 지시 배칭).
반영 사항: P1~P4 라벨을 III의 소절 구조로 정확 대응(문제 정식화 = CMDP + 클래스별 J_c/ρ_c),
H1~H3을 IV에 HYPOTHESES.md 문언 그대로 대응시키고 반증 조건(p≥0.05, 10%, 5%p, 5시드
Welch)은 V에 원문 임계값 그대로 이식, V는 규칙 6 전 항목(환경 SafeMetaDriveEnv+k=5/8
클래스 구성 / 지표 정의 6종 / 베이스라인 ①~④ / 예상 결과 / 반증 조건) 충족. R1 준수:
S30은 "separates training from test maps"까지만 서술(50/50 수치 없음). † 규약을 S30 스텝당
cost·S31 44×5·S32 8유형·S18·S03 단일출처 세부사항에 적용. S41(ScenarioNet) References
신규 등재(SOURCES 기등록·활성). 누계 2,899/3,850w.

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
