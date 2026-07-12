# 리서치 조건 (CONDITION) — 모든 에이전트가 매 회차 가장 먼저 읽는 파일

## 도메인 (고정 조건)

**강화학습(RL) 기반 자율주행 — 안전성(Safety)에 최대 가중치**

연구 방향의 1차 조건은 **`안중현.md` §1** (실패 분류 → subtask별 reward shaping/커리큘럼 라인)이다.
구체적인 논문 주제(각도·제목)는 고정하지 않는다: SCOUT/SELECT 페이즈에서 에이전트가
최근(2024–2026) 연구를 직접 파악해 **그 방향 안에서 워크숍에 제출할 만한 주제를 스스로 선정**한다
(선정 기준은 `harness/rules/TOPIC_RULES.md`). 선정된 주제는 `research/TOPIC.md`에 고정되며,
이후 모든 페이즈는 그 주제를 조건으로 삼는다.

## 목표 (이 순서대로 달성)

1. 최근 연구 지형을 훑고 IROS 워크숍 적합 주제를 선정한다.
2. 선정 주제에서 **문제점(한계·갭)**을 근거와 함께 파악한다.
3. 문제점을 해결할 **검증 가능한(falsifiable) 가설**을 세운다.
4. 에이전트 간 **교차 검증(cross-check)**으로 출처·주장·가설의 무결성을 확인한다.
5. **논문 본문 4페이지**(references·appendix 제외, IEEE 2단 포맷 기준)로 작성하고 리뷰 루프를 통과시킨다.

## 탐색 축 (SCOUT 페이즈의 커버리지 기준)

- **A1. Safe RL 방법론** — constrained RL(CMDP, Lagrangian), safety shielding, safe exploration, risk-sensitive RL
- **A2. 자율주행 아키텍처에서 RL의 위치** — End-to-End vs modular, RL 정책 위의 안전 계층(safety filter, RSS, CBF)
- **A3. 평가·검증** — 시뮬레이터(CARLA, MetaDrive, nuPlan 등), 벤치마크, 안전성 지표, sim2real 갭
- **A4. 최신 흐름** — foundation model/VLA와 RL의 결합, RLHF류 접근, 2024–2026 워크숍·학회 동향

## 범위 제한 (out of scope)

- 자율주행 이외 도메인의 Safe RL 일반론 → 근거 보강용 인용만 허용
- 센서·하드웨어 자체 연구
- **실차 실험이 필요한 가설** — 시뮬레이션으로 검증 가능한 가설만 (해커톤 제약)

## 산출물 규격

- **논문(paper/DRAFT.md): 영어**, 워크숍 스타일, **본문 최대 4페이지**
  — references·appendix는 **분량에 아예 포함하지 않는다** (섹션별 분량 예산은 WRITING_RULES.md)
- 내부 리서치 노트·상태 파일: 한국어 (핵심 용어 영문 병기)
