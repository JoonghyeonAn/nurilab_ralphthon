# Q2. 어떤 실패 taxonomy로 조건화할 수 있는가

## 핵심 답변

조작 가능한(operational) 이산 실패/시나리오 분류는 이미 벤치마크에 존재한다 — 새로 발명할
필요 없이 "가져다 조건화"할 수 있다. 1차 후보는 Bench2Drive의 5능력 분류(Merging /
Overtaking / Emergency Brake / Give Way / Traffic Sign, 44개 시나리오) [단일출처-S31, 원문
확인], 2차 후보는 SafeBench의 NHTSA pre-crash 파생 8유형 [단일출처-S32, 원문 확인], nuPlan의
70+ 자동 태깅 시나리오 타입 [단일출처-S34]. 시나리오 메타데이터 기반 분류(규칙적, 지연 없음)를
기본으로 하고, VLM 분류기는 실현 가능하나(주행 장면 구조화 서술 [S36], 코너케이스 기술 [S37],
크래시 리포트 14유형 분류 92%+ [S19]) 신뢰성·지연 한계가 문서화되어 있어 [S38][단일출처-S07]
확장 경로로만 다룬다.

## 세부 근거

- Bench2Drive: 44 시나리오 × 5 ability 그룹, 시나리오명 전수 확보 (예: Emergency Brake 그룹에
  DynamicObjectCrossing, PedestrianCrossing, StaticCutIn 등 12종) [단일출처-S31 — 원문 목록
  확인(Table 2·7)].
- SafeBench: Straight Obstacle / Turning Obstacle / Lane Changing / Vehicle Passing / Red-light
  Running / Unprotected Left-turn / Right-turn / Crossing Negotiation의 8유형, RL 에이전트
  (DDPG/SAC/TD3/PPO) 평가표 존재 [단일출처-S32 — 원문 확인].
- MetaDrive: 유형 분류 대신 accident_prob 파라메트릭 제어 + ScenarioNet으로 실주행 long-tail
  임포트 [검증됨-S30,S41] → 클래스 정의는 시나리오 구성으로 실현.
- VLM 실패 분류 실현 가능성: DriveLM(Graph VQA, 360k QA) [단일출처-S36], CODA-LM(코너케이스
  9,768장면) [단일출처-S37], CrashLLM(14유형 92%+) [단일출처-S19].
- VLM 신뢰성 반대 근거: 시각 근거 없는 그럴듯한 답변 생성, 입력 손상 민감 [단일출처-S38];
  semantic inference의 본질적 지연 [단일출처-S07].

## 수정 이력

- (PATCH, audit-c1 반영) C1: [검증됨] 단일 ID 태그를 [단일출처]로 강등 (원문 직접 확인 사실은
  별도 표기로 분리).

## 기존 접근의 한계

- 이 분류들은 전부 **평가·테스트용**으로 쓰이고 훈련 신호로 되먹임되지 않는다 [갭분석].
- CurricuVLM은 분류 대신 자유형 VLM 서술을 쓴다 — 재현성·감사가능성(auditability)이 약함
  [단일출처-S09].

## 미해결 의문

- 클래스 수 k의 선택(5 vs 8 vs 44)이 적응 안정성에 미치는 영향 — ablation 필요.
- 시나리오 타입 ≠ 실패 유형(같은 시나리오에서 다른 실패 가능) — 1차 근사로 "실패가 발생한
  시나리오 클래스"를 쓰고 한계에 명시할 것.
