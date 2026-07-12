# REVIEW r1 — paper/DRAFT.md (REVIEW_ROUND 1)

- 일시: 2026-07-12 (리뷰어 회차, 마감 15:30 경과 후 완결)
- 대상: `paper/DRAFT.md` (WRITE 완료판, 커밋 2592f08 기준) — Abstract~VII + References
- 대조 산출물: `research/TOPIC.md`, `PROBLEMS.md`, `HYPOTHESES.md`, `SOURCES.md`
- 판정: **ACCEPT** (판정 규칙 기계 적용 — 하단 참조)

---

## 1. 인용 무결성 스팟체크 (3건, SOURCES.md + 실제 웹 출처 대조)

**SC1. [S20] CARLA Leaderboard 인프랙션 계수 (§I)** — 본문: "0.50 for hitting a
pedestrian, 0.60 for a vehicle, 0.70 for running a red light".
→ leaderboard.carla.org/evaluation_v1_0/ 실접속: 보행자 0.50 / 차량 0.60 / 신호 0.70
**세 수치 모두 정확 일치**. 뉘앙스: 실제 집계는 기하급수(계수^발생횟수의 곱을 route
completion에 곱함)이나, 본문의 "multiplies a route's score by type-specific infraction
coefficients"는 인프랙션 1건당 해당 계수를 곱하는 것과 동치인 허용 가능한 단순화. **일치.**

**SC2. [S31] Bench2Drive 44시나리오·5능력군 (§II·III·V)** — 본문: "groups 44 scenarios
into five ability groups — Merging, Overtaking, Emergency Brake, Give Way, Traffic Sign".
→ arXiv:2406.03877 초록: 44 interactive scenarios, NeurIPS 2024 D&B 채택, 저자 5인
(Jia/Yang/Li/Zhang/Yan) 모두 References 표기와 일치. NeurIPS 프로시딩스 PDF 검색으로
5개 능력군 명칭·구성(Merging 16, Overtaking 9, Emergency Brake 12, Give Way 2,
Traffic Sign 18) 확인. **일치** — †(단일출처) 표기는 보수적이었고 이번 교차 확인으로
실질 corroborate 됨.

**SC3. [S32] SafeBench NHTSA 8유형 (§III·V)** — 본문: "derives eight safety-critical
scenario types from NHTSA pre-crash typology".
→ arXiv:2206.09682: 제목·NeurIPS 2022 D&B 게재 확인. 웹 검색 교차: NHTSA pre-crash
요약 기반 8개 대표 시나리오 유형(+유형당 10 route 변형, 총 2,352 테스트 시나리오)
확인. **일치.**

**스팟체크 3/3 일치 → 축3 감점 없음.**

## 2. 분량 재검증 (독립 재측정 — wc 공백 분할, 헤딩·인용 태그 포함)

| 섹션 | 리뷰어 실측 | WRITER 집계 | 예산 | 판정 |
|---|---|---|---|---|
| Title + Abstract | 143 | 143 | 150 | OK |
| I. Introduction | 625 | 633 | 650 | OK |
| II. Related Work | 545 | 547 | 550 | OK |
| III. Problem Formulation | 460 | 456 | 500 | OK |
| IV. Proposed Hypothesis & Method | 602 | 597 | 800 | OK |
| V. Experimental Design | 527 | 523 | 700 | OK |
| VI. Limitations & Safety | 342 | 341 | 350 | OK |
| VII. Conclusion | 142 | 141 | 150 | OK |
| **합계** | **3,386** | **3,381** | **3,850** | **예산 내** |

측정 도구 차이(wc -w vs PowerShell Measure-Object)로 섹션당 ±수 단어 오차 — 판정에
영향 없음. References·Word Count 절은 규칙대로 제외. **4페이지 예산 준수. 축5 감점 없음.**

## 3. 필수 항목·잔여 이슈 체크

- **FARL 구분 (의무)**: §II 1문단에 명시 — 회피/복구·단일범주·manipulation vs
  분류→cost 구조·커리큘럼·driving. **충족.**
- **S42 구분 문구**: §II — "sample-level, score-maximizing correction" vs "scenario
  level ... constraint satisfaction". 세션 합의 문구와 정합. **충족.**
- **ReCoVLA·SARM·LRM 구분 각 1~2문장** (WRITING_RULES 4): §II에 모두 존재. **충족.**
- **R1 (S30 50/50 수치 금지)**: 본문 전체에 50/50 없음 — "separates training from
  test maps"까지만. **준수.**
- **R2 (갭분석 표현)**: "gap analysis spanning 12 search queries across two
  independent literature sweeps" — "[검증됨-갭분석]" 이식 없음. **준수.**
- **† 규약 일관성**: §I 말미 각주로 정의, §I~VI 전반에 단일출처 주장에 일관 적용,
  §VI에서 한계 재명시. `[미검증]` 주장 본문 사용 없음. **준수.**
- **P1~P4 대응**: §I·§III의 문언·근거가 PROBLEMS.md와 정확 대응. **준수.**
- **H1~H3 대응**: 반증 조건 임계값(p≥0.05·10%·5pp·5시드, H3 진동폭·붕괴빈도)이
  HYPOTHESES.md와 일치. 단 **H1 문언에서 "리턴(return)" 누락** — 하단 F1.
- **저자 표기 NuRiLab / 과장 어휘 금지**: 준수 ("significant"는 통계 검정 문맥 한정).

## 4. 루브릭 채점 (각 축 근거 2문장)

**축1. 문제 정의 명확성 — 5/5.** §I이 P1(희소 클래스 신호 소거)·P2(평가-훈련 불일치)를
[S18][S30][S20][S34] 근거와 함께 선명하게 제시하고, §III의 Problem statement가 P1~P4를
(i)~(iii) + 단일 신호 조건으로 정확히 형식화한다. research/PROBLEMS.md의 4개 문제와
문언·근거가 정확히 대응하며, long-tail 실패·안전성 문제의식이 전 섹션을 관통한다.

**축2. 가설의 검증가능성·참신성 — 4/5.** H1~H3 모두 수치 임계값이 있는 반증 조건을
§V에 명시했고 FARL·ReCoVLA·SARM·LRM·S42 구분이 §II에 각각 서술되어 5점 기준의 필수
요건 자체는 충족한다. 다만 H1 문언이 HYPOTHESES.md의 "성공률·리턴의 유의한 손실 없이"
에서 "리턴"을 누락해 정확-대응 기준(WRITING_RULES 3)에 미달하고(F1), k=5 매핑 미실체화
(F3)·H2 기대결과와 반증지표의 불일치(F4)가 남아 1점 감점한다.

**축3. 근거·인용 무결성 — 5/5.** 스팟체크 3건([S20] 계수 3종 수치, [S31] 44시나리오·
5능력군, [S32] NHTSA 8유형) 모두 원 출처와 일치했고, 특히 S20은 소수점 수치까지
정확했다. 본문에 [미검증] 주장이 없고 단일출처 주장은 † 규약으로 일관 표기 후 §VI에서
한계를 재명시한다 (References의 ‡ 8건 서지 확정은 제출 전 필요 — F2 — 이나 본문 주장
무결성 결함은 아니다).

**축4. 안전성 논의 깊이 — 5/5.** §VI가 reward hacking 리스크를 P4 → 가드 3종(승수
클리핑·신뢰 게이팅·쿼터 플로어) → H3 반증 조건으로 이어지는 구체적 방어 구조로 다루고,
GR[S06] 이식의 미검증성까지 명시한다. 시나리오-클래스 프록시의 편향, VLM 온라인 분류
배제 근거([S07]†·[S38]), 단일출처·시뮬레이션 한정·무결과 공시까지 — 안전성 논의가
장식이 아니라 설계 요소로 통합되어 있다.

**축5. 구성·명료성·분량 — 5/5.** WRITING_RULES의 8섹션 구조를 그대로 따르고 독립
재측정 결과 전 섹션 예산 내(합계 3,386/3,850)로 4페이지 예산을 준수한다. §I 불일치
제시 → §III 형식화 → §IV 닫힌 루프 → §V 반증 조건 → §VI 리스크 회수로 이어지는 논리
흐름이 자연스럽고, 저자 표기·문체 규칙도 준수한다.

## 5. 판정 (기계적 적용)

축1 5 / 축2 4 / 축3 5 / 축4 5 / 축5 5 — **모든 축 ≥ 4 → ACCEPT** (합 24/25).

## 6. 피드백 (카메라레디 전 권고 — ACCEPT이므로 REVISE 불요, 제출 전 반영 권장)

- [ ] F1. [축2 | §IV H1] H1 문언이 "without significant loss of overall success rate"로
      HYPOTHESES.md H1의 "성공률·리턴" 중 return을 누락
      → "…overall success rate or return"으로 한 단어 추가해 research/와 정확 대응시킬 것
      (반증 조건은 양쪽 다 성공률만 정량화하므로 그 외 변경 불요).
- [ ] F2. [축3 | References] ‡ 표기 8건(S12·S14·S16·S17·S43·S44·S45·S47)의 저자·원제
      미확정 → 제출 전 각 arXiv ID로 서지를 확정하고 SOURCES.md의 "(확인 예정)" 행을
      해소할 것 (본문 주장은 원문 확인됨 — 서지 메타데이터만 미완).
- [ ] F3. [축2 | §V] "mapping MetaDrive scenario compositions onto Bench2Drive's five
      ability groups"가 선언에 그침 → 능력군당 예시 구성 1개씩의 매핑 표를 appendix
      (예산 외)에 추가하고, MetaDrive에 자연 대응물이 없는 군(예: Traffic Sign)의 처리
      방침을 한 문장 명시할 것.
- [ ] F4. [축2 | §V] H2 기대결과는 "'no critical-class violation' 기준을 더 자주 만족"
      을 주장하나 반증 조건은 worst-class 실패율만 검정 → 위반률 지표에도 동일한 5시드
      유의성 검정을 부여하거나, 해당 문장을 보조(descriptive) 지표로 명시 강등할 것.
- [ ] F5. [축5 | §IV·V] 가드 하이퍼파라미터 λ_max·n_min·ε·윈도 길이의 계획값/탐색
      범위 부재 → §V Protocol에 반 문장 또는 appendix 표로 추가할 것.
- [ ] F6. [축3 | §I] "[S20][S31]" 이중 인용 중 S31(Bench2Drive)이 v1.0 계수와 동일한
      값을 쓰는지 미확인 → 확인 후 유지하거나 [S20] 단독 인용 + "per infraction event"
      한 마디로 기하급수 집계 뉘앙스를 정밀화할 것.

## 7. 전이

- 판정 ACCEPT → **PHASE: DONE** (reviewer.md 전이 조건). 최종 점수·잔여 권고는
  STATE.md에 기록. F1~F6은 미해결 이슈가 아닌 제출 전 권고 사항.
