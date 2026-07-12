# 루프 상태 (매 회차 마지막에 갱신 — 다음 회차의 유일한 인수인계 통로)

PHASE: CROSSCHECK
CROSSCHECK_ROUND: 0
REVIEW_ROUND: 0

NEXT_TASK: verifier 역할로 research/* 전체를 CROSSCHECK_RULES.md 체크리스트에 따라 감사하고
research/crosscheck/audit-c1.md 작성. 특히 (i) "(확인 예정)" 표기 소스들의 실존 스팟체크,
(ii) H1의 반증 조건 구체성, (iii) S42(Unleashing VLA from Failures)와의 신규성 구분 검증.

LAST_ITERATION: 세션 직접 수행 (2026-07-12, SCOUT 3차~HYPOTHESES 고속 진행) — 리서치 서브에이전트
4종 수합(시드 14건 전수 검증→S21~S29, 갭 분석→S09~S20, 벤치마크→S30~S41, 워크숍·경쟁작→S42~S46).
TOPIC.md 확정(T1 "실패 taxonomy 조건화 cost 적응+커리큘럼", 28/30), findings 3건(q1~q3),
PROBLEMS 4건(P1~P4), HYPOTHESES 3건 중 H1 선정 (H2·H3은 보조 분석으로 흡수).

## 인수인계 메모

- (세션) 루프 스크립트는 STOP으로 정지 상태 — 재개하려면 STOP 파일 삭제 후 loop.ps1 실행.
  단 iter 2가 계획했던 시드 3차 배치(S09부터)는 세션이 다른 번호 체계로 이미 완료(S21~S29) —
  재개 시 NEXT_TASK 기준으로 진행할 것.
- (세션) 최위험 경쟁작 = S42 (실패 3범주→RL 피드백, AD, NAVSIM). related work 정면 구분 필수.
- (세션) CoIRL-AD 수치는 "≈18% 순수 충돌률 감소(0.22%→0.18% vs LAW)" [검증됨-S01]로 인용.
  27%는 L2 가중(L2·Col) 지표 — ICML 카메라레디 초록 표현. 혼용 금지.
- (iter 2) [S04] FARL의 "실패 73.1% 감소"는 arXiv 초록에서 확인됨 (IR failures 73.1%↓, 성능 11.3%↑)
  — `[단일출처-S04]`. 단 도메인은 **manipulation**, 학회 채택 미확인 → 신뢰도 '중'.
- (iter 2) [S08] "ReCouPLe"는 프레임워크명, 논문 제목은 "Causally Robust Reward Learning from
  Reason-Augmented Preference Feedback" (ICLR 2026, USC).
- (iter 2) [S05] CaP-RL은 CaP-X 프레임워크의 구성요소 — 한 논문.
- (iter 1) [S03] 실제 제목 "Position: Good Embodied Reward Models Need Bad Behavior Data"
  (ICML 2026 position spotlight).
- (iter 1) [S02] FTC는 arXiv 버전 미발견 — ICML 포스터 페이지가 유일 서지 근거.
