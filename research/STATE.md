# 루프 상태 (매 회차 마지막에 갱신 — 다음 회차의 유일한 인수인계 통로)

PHASE: SCOUT
CROSSCHECK_ROUND: 0
REVIEW_ROUND: 0

NEXT_TASK: 시드 확인 3차 배치(마지막) — 안중현.md §4~§5의 미확인 항목 중 ReCoVLA(arXiv 2606.09630),
SARM/SARM2(SARM은 ICLR 2026 poster), LRM(arXiv 2603.16065), Compositional Behavioral Semantics,
World models position 중 3~5건을 확인해 SOURCES.md에 등록하라 (S09부터). ReCoVLA(최근접 경쟁작)와
SARM(subtask reward 선행) 우선. 이후 남는 시드(RoboReward, Robometer, RoboProcessBench)는
DEEPDIVE에서 필요 시 확인해도 된다 — 3차 배치가 끝나면 탐색 축 A1~A4 검색으로 넘어갈 것.

LAST_ITERATION: iter 2 (2026-07-12, SCOUT) — 시드 2차 배치 5건 확인·등록: [S04] FARL, [S05] CaP-X,
[S06] Gradient Regularization, [S07] TIC-VLA, [S08] ReCouPLe. 전부 실존 확인 (S04만 신뢰도 중, 나머지 상).

## 인수인계 메모

- (iter 2) [S04] FARL의 시드 수치 "실패 73.1% 감소"는 **arXiv 초록에서 직접 확인됨** (IR failures
  73.1%↓, 성능 11.3%↑) — `[단일출처-S04]`로 사용 가능. 단 FARL의 도메인은 자율주행이 아니라
  **real-world manipulation**이고 학회 채택 미확인(arXiv만) → 신뢰도 '중'.
- (iter 2) [S08] 시드명 "ReCouPLe"는 프레임워크명, 실제 논문 제목은 "Causally Robust Reward
  Learning from Reason-Augmented Preference Feedback" (ICLR 2026, USC). 인용 시 실제 제목으로.
- (iter 2) [S05] CaP-RL은 독립 논문이 아니라 CaP-X 프레임워크의 구성요소 — 시드의 "CaP-X / CaP-RL"
  병기는 한 논문을 가리킴.
- (iter 1) [S01] CoIRL-AD의 시드 수치 "충돌률 27% 상대 감소"는 arXiv 초록에 **없음** — 논문에 쓰려면
  원문(PDF) 본문에서 확인 필요, 그 전까지 `[미검증]`. arXiv v2가 2026-06-15에 나왔으니 v2 기준 확인 권장.
- (iter 1) [S03]의 실제 제목은 "Position: Good Embodied Reward Models Need **Bad Behavior Data**"
  (시드의 "bad robot data"는 통칭). ICML 2026 position track **spotlight**.
- (iter 1) [S02] FTC는 arXiv 버전을 못 찾음 — ICML 포스터 페이지가 유일한 서지 근거.
- (이전 회차가 다음 회차에게 남기는 말. 최근 것이 위로 오게 추가)
