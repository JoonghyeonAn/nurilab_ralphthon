# 논문 작성 규칙 (WRITE / REVISE 페이즈 — WRITER 전용)

## 분량 제약 (절대)

- **본문 최대 4페이지** (IEEE 2단 워크숍 포맷 기준). **references와 appendix는 분량에 아예 넣지 않는다.**
- 마크다운에서는 페이지를 잴 수 없으므로 아래 **섹션별 단어 예산**으로 강제한다
  (합계 ≈ 3,850 단어 ≈ 2단 4페이지). 예산은 상한이다 — 미달은 허용, 초과는 금지.

| 섹션 | 단어 예산 (상한) |
|---|---|
| Title + Abstract | 150 |
| I. Introduction | 650 |
| II. Related Work | 550 |
| III. Problem Formulation | 500 |
| IV. Proposed Hypothesis & Method | 800 |
| V. Experimental Design | 700 |
| VI. Limitations & Safety Discussion | 350 |
| VII. Conclusion | 150 |
| **합계** | **3,850** |
| References | 예산 외 (분량 미포함) |
| Appendix | 예산 외 (선택 — 없어도 됨) |

- WRITE 완료 시(그리고 REVISE로 본문이 바뀔 때마다) 섹션별 실제 단어 수 집계표를
  DRAFT.md 하단 "## Word Count"에 기록한다.

## 구조·내용 규칙

1. 언어: **영어**. 한 회차 = 한 섹션. 이미 쓴 섹션은 REVISE 페이즈에서만 수정.
   **저자 표기는 "NuRiLab" 단일 저자** (개인명 쓰지 않음 — 인간 지시 2026-07-12).
2. 모든 사실 주장에 `[S##]` 인용. `[미검증]`·`[미해결-감사지적]` 주장은 본문 사용 금지,
   `[단일출처]`는 본문에서 그 한계를 명시.
3. 논문의 문제·가설은 research/의 P-ID, H-ID와 정확히 대응해야 한다 (논문에서 몰래 바꾸기 금지).
4. **Related Work 필수**: FARL과의 구분(실패 회피/복구 vs 실패 분류→커리큘럼)을 명시적으로 서술 —
   ReCoVLA·SARM·LRM 라인과의 차별점도 각 1~2문장.
5. 문체: 담백한 학술 영어. 과장 금지("novel", "first-ever", "significant" 등은 근거 있는 비교가 있을 때만).
6. V. Experimental Design은 시뮬레이션으로 실제 수행 가능한 수준으로 구체화:
   환경 이름 / 지표 정의(무엇을 어떻게 세는지) / 베이스라인 / 예상 결과 / **가설의 반증 조건**.
7. VI에는 우리 스킴의 reward hacking 리스크와 방어(안중현.md §1)를 반드시 포함.
