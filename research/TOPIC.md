# 선정 주제 (SELECT 확정 2026-07-12 — 이후 페이즈는 이 문서를 조건으로 삼는다. 무단 변경 금지)

## 주제문

**분류된 실패 유형(failure taxonomy)을 1급 학습 신호로 삼는 안전 RL 자율주행:
유형별 cost 가중치의 온라인 적응(1차 기여) + 실패 클래스 쿼터 기반 커리큘럼(2차 기여)의 닫힌 루프.**

- 영문 가제: *"Failure Taxonomy as a Learning Signal: Class-Conditioned Cost Adaptation
  and Curriculum for Safe RL Autonomous Driving"*
- 짧은 이름(방법명): **FT-CoCA** (Failure-Taxonomy-conditioned Cost adaptation and Curriculum Allocation) — WRITE 페이즈에서 조정 가능

## 선정 사유

- TOPICS.md 채점표: T1 = 28/30 (안전성 기여 만점 ×2 가중). 채점 근거는 TOPICS.md 참조.
- 핵심 갭 [갭분석·경쟁작 조사 교차 확인]: 명시적 실패 taxonomy로 **유형별 cost/penalty 가중치를
  온라인 적응**시키는 AD/임바디드 RL은 12종 검색어(두 에이전트 합산)에서 미발견.
  커리큘럼 축 단독은 혼잡 → 반드시 (a)+(b) 결합 프레이밍.

## 포지셔닝 (related work에서 정면 구분할 대상 — 의무)

| 구분 대상 | 그쪽 | 우리 |
|---|---|---|
| FARL [S04] | 단일 범주(개입요구 실패)의 회피·복구, manipulation | 다범주 taxonomy를 학습 신호로, driving |
| CurricuVLM [S09] | VLM 자유형 실패 서술→맞춤 시나리오 생성 (보상 조정은 보고되지 않음) | 이산 taxonomy→cost 가중 적응 + 클래스 쿼터 샘플링 |
| ROAD [S10] | 책임 소재 단일 축→충돌 페널티 스케일 (커리큘럼 없음) | 다축 실패 유형, 가중은 온라인 적응, 커리큘럼 결합 |
| Unleashing VLA from Failures [S42] | 실패 3범주 진단→교정 **샘플 수준** 재주입 (VLA 파인튜닝, 점수 최대화) | **시나리오 수준** 클래스 쿼터 + cost/제약 구조 적응 (제약 만족) |
| SERA [S43] | LLM 실패 분석→시나리오 검색·파인튜닝 (RL 아님) | RL 훈련 루프 내 적응 |
| Seeing Before Colliding [S40] | 사전(anticipatory) VLM 위험 cost | 사후(post-failure) 분류 통계 기반 적응 |
| Multi-constraint Lagrangian [S16][S17] | 수동 정의 제약 채널의 승수 적응 | taxonomy가 채널 구조 자체를 정의·갱신 |
| Auto MC-Reward [S44] / LLM 보상 수정 [S45] | 보상 코드 재작성 (설계 결함 진단) | 가중 벡터의 온라인 적응 (에이전트 실패 진단) |
| ReCoVLA [S24] | VLA 실패 **복구**용 reward 재컴파일 (manipulation) | 분류→가중·커리큘럼, driving 제약 RL |
| SARM/SARM2 [S26][S27] | 태스크 **스테이지** 조건 reward model (taxonomy·안전 제약 무관) | 실패 클래스 조건 cost 채널 |
| LRM [S21] (RoboReward [S22]·Robometer [S23] 계열) | VLM 온라인 reward 생성 (범용 로봇 reward model) | VLM 비사용 상태기반 제약 RL — reward 모델을 학습하지 않음 |

## 타깃 워크숍 (실존 확인 [S46])

- 1순위: **Safe World Models for Trustworthy Embodied AI @ IROS 2026** (10/1, Pittsburgh)
- 2순위: AI Meets Autonomy @ IROS 2026 / HEAI @ IROS 2026 (4p excl. refs 전례)
- 마감 예상: 8월 말~9월 초 (2025 전례) — CFP 공개 시 개별 확인 필요

## 핵심 질문 3개 (DEEPDIVE는 이 단위로 진행)

- **Q1. 왜 균일 실패 페널티가 안전을 제한하는가?** — 균일/고정 페널티 관행의 실증적 한계와
  유형 차등의 근거 (평가 체계는 이미 차등 [S20], 훈련은 균일 [S11], long-tail 희소성 [S18]).
- **Q2. 어떤 실패 taxonomy로 조건화할 수 있는가?** — 벤치마크에 이미 존재하는 조작 가능한
  이산 분류 (Bench2Drive 5능력/44시나리오 [S31], SafeBench NHTSA 8유형 [S32], nuPlan 70+ 타입 [S34])
  와 VLM 분류기의 실현 가능성·한계 ([S36][S37][S38][S19]).
- **Q3. 유형별 가중을 어떻게 안전하게 적응시키는가?** — multi-constraint Lagrangian 기반
  클래스별 승수 [S16][S17][S30], 적응 스킴의 reward hacking 리스크와 방어 [S06],
  클래스 쿼터 커리큘럼과의 결합 설계.

## 범위 제한

- 실차 실험 없음 — SafeMetaDriveEnv [S30] (+옵션: Bench2Drive 시나리오 클래스 [S31]) 시뮬레이션만.
- VLM **온라인** 실패 분류(T3)는 다루지 않음 — 시나리오 메타데이터/규칙 기반 분류를 1차로 하고
  VLM 분류는 확장 논의로만 (지연 문제 [S07], 신뢰성 한계 [S38] 인용).
- E2E 인지 스택 없음 — 상태 기반 RL (MetaDrive 표준 관측).
