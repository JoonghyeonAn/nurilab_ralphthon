# 루프 상태 (매 회차 마지막에 갱신 — 다음 회차의 유일한 인수인계 통로)

PHASE: DONE
CROSSCHECK_ROUND: 2
REVIEW_ROUND: 1

NEXT_TASK: 없음 — 하네스 종결 (REVIEW r1 판정 ACCEPT → DONE, reviewer.md 전이 조건).
선택 후속(제출 전 카메라레디 권고, paper/reviews/review-r1.md §6): F1 H1 문언에 "or return"
추가(정확 대응), F2 References ‡ 8건 서지 확정, F3 k=5 매핑 표 appendix, F4 H2 위반률
지표 검정 명시, F5 가드 하이퍼파라미터 값, F6 S31 계수 확인. 전부 권고 — 필수 아님.

## 최종 결과 (2026-07-12)

- **REVIEW r1 판정: ACCEPT** — 축1 5 / 축2 4 / 축3 5 / 축4 5 / 축5 5 (합 24/25).
- 인용 스팟체크 3/3 일치([S20] 계수 3종 수치 정확, [S31] 44시나리오·5능력군 프로시딩스
  교차 확인, [S32] NHTSA 8유형 확인). 분량 독립 재측정 전 섹션 예산 내(3,386/3,850).
  FARL·S42 구분, R1·R2, † 규약, P/H 대응 전부 통과 (유일 감점: H1 문언 return 누락 = F1).
- 최종 산출물: paper/DRAFT.md (본문 4p 예산 내, 무결과 가설·프로토콜 논문),
  paper/reviews/review-r1.md, research/{TOPIC,PROBLEMS,HYPOTHESES,SOURCES}.md.

## 인간 지시 (2026-07-12, 우선 적용)

- **마감 15:30** — WRITE 페이즈에서는 "한 회차 = 한 섹션" 규칙 대신 **회차당 2~3섹션 배칭 허용**.
  단 분량 예산(WRITING_RULES)과 인용 규칙은 그대로 준수.
- **논문 저자 표기 = "NuRiLab"** (WRITING_RULES에도 반영됨).

LAST_ITERATION: REVIEW 1회차 — reviewer 역할로 DRAFT.md 전체 심사, 산출물
paper/reviews/review-r1.md 하나(DRAFT·research/* 무수정, 가드레일 5 준수). 스팟체크
3건 웹 대조 전부 일치, 분량 wc 독립 재측정 전 섹션 예산 내, 필수 항목(FARL·S42·R1·
R2·†·P/H 대응) 전부 통과. 판정 ACCEPT(24/25) → PHASE: DONE. 잔여 권고 F1~F6은
review-r1.md §6 (체크박스, 카메라레디 전 반영 권장).

(이전) WRITE 3회차(마지막) — VI. Limitations & Safety Discussion(341/350w) +
VII. Conclusion(141/150w) 작성 → **WRITE 완료, 전 섹션 예산 내 (합계 3,381/3,850w)**.
VI에 NEXT_TASK 필수 4항목 전부 반영: ① reward hacking 리스크·방어(S06 GR 인용, 클리핑·
신뢰 게이팅·쿼터 플로어가 IV의 가드임을 명시, H3가 방어 필요성을 실험 질문으로 전환 —
규칙 7 충족) ② "실패가 발생한 시나리오의 클래스" 1차 근사의 한계(시나리오 유형≠실패
유형 혼동, k 조립도 트레이드오프 — III의 "Section VI discusses" 예고 이행, findings q2)
③ VLM 온라인 분류는 지연 [S07]†·신뢰성 [S38] 한계로 설계상 범위 외, 오프라인 확장
경로로만 유지(HYPOTHESES 폐기 항목 정합) ④ 단일출처(†) 주장 다수 + 시뮬레이션 한정
검증 + 무결과(가설·프로토콜 논문) 명시. S07(TIC-VLA) References 신규 등재(SOURCES
기등록·활성 확인). Word Count 표 전 섹션 실측으로 갱신.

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
