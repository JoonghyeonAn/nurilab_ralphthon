# 출처 대장 (append-only — 재번호·삭제 금지, 잘못된 항목은 상태를 '폐기'로)

등록 규칙: `harness/rules/RESEARCH_RULES.md`. 등록된 소스만 `[S##]`로 인용 가능.

| ID | 제목 | 저자/기관 | 연도 | 링크/arXiv | 유형 | 신뢰도 | 관련 | 상태 |
|---|---|---|---|---|---|---|---|---|
| S01 | CoIRL-AD: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving | Xiaoji Zheng, Ziyuan Yang, Yanhao Chen, Yuhang Peng, Yuanrong Tang, Gengyuan Liu, Bokui Chen, Jiangtao Gong | 2025 (arXiv v1) / ICML 2026 poster | arXiv:2510.12560, https://icml.cc/virtual/2026/poster/62362 | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / A2·A4 / long-tail reward signal 보완 | 활성 |
| S02 | Focus-Then-Contact: Speeding Up Robotic Contact-Rich Task Learning with Affordance-Guided Real-World Residual Reinforcement Learning | Guanren Qiao, Ruixiang Ouyang, Sheng Xu, Ruixing Jin, Yueci Deng, Yunxin Tai, Kui Jia, Guiliang Liu | 2026 (ICML poster) | https://icml.cc/virtual/2026/poster/66289 (arXiv ID 미확인) | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / semantic 영역 → reward 유도, 방법론 비교 기준 | 활성 |
| S03 | Position: Good Embodied Reward Models Need Bad Behavior Data | Ran Tian, Yilin Wu, Andrea Bajcsy (CMU) | 2026 | arXiv:2606.01036 | position paper (ICML 2026 position track spotlight) | 상 | 시드 Tier1 / 실패 데이터 → reward model 정렬, motivation 논거 | 활성 |
| S04 | Failure-Aware RL: Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation (FARL) | Huanyu Li, Kun Lei, Sheng Zang, Kaizhe Hu, Yongyuan Liang, Bo An, Xiaoli Li, Huazhe Xu | 2026 | arXiv:2601.07821 | arXiv 프리프린트 | 중 | 시드 Tier3 / related work 구분 의무 대상 (실패 회피·복구 vs 우리: 실패 분류→커리큘럼) | 활성 |
| S05 | CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation (CaP-RL 포함) | Letian Fu, Justin Yu, Karim El-Refai 외 13명 (Fei-Fei Li, Yuke Zhu, Ken Goldberg, Linxi Fan 포함) | 2026 | arXiv:2603.22435, https://icml.cc/virtual/2026/poster/66369 | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / verifiable reward(RLVR)→manipulation, reward 설계 근거 | 활성 |
| S06 | Gradient Regularization Mitigates Reward Hacking in RLHF and Verifiable Rewards (v2 2026-07-03 개명 — v1 제목 "…Prevents…") | Johannes Ackermann, Michael Noukhovitch, Takashi Ishida, Masashi Sugiyama (RIKEN AIP) | 2026 | arXiv:2602.18037 | 학회 논문(ICML 2026) | 상 | 시드 Tier2 / adaptive reward 스킴의 reward hacking 방어 레퍼런스 — 인용 시 v2 제목 사용 | 활성 |
| S07 | TIC-VLA: A Think-in-Control Vision-Language-Action Model for Robot Navigation in Dynamic Environments | Zhiyu Huang, Yun Zhang, Johnson Liu, Rui Song, Chen Tang, Jiaqi Ma (UCLA Mobility Lab) | 2026 | arXiv:2602.02459, https://icml.cc/virtual/2026/poster/65809 | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier2 / semantic inference latency — VLM 실패 분류의 온라인 확장 시 지연 문제 | 활성 |
| S08 | Causally Robust Reward Learning from Reason-Augmented Preference Feedback (ReCouPLe) | Minjune Hwang, Yigit Korkmaz, Daniel Seita, Erdem Bıyık (USC) | 2026 | arXiv:2603.04861 | 학회 논문(ICLR 2026) | 상 | 시드 Tier3 / 자연어 rationale로 reward의 causal confusion 보정 — 워크숍 스토리 프레이밍 접속점 | 활성 |
| S09 | CurricuVLM: Towards Safe Autonomous Driving via Personalized Safety-Critical Curriculum Learning with Vision-Language Models | Zihao Sheng, Zilin Huang, Yansong Qu, Yue Leng, Sruthi Bhavanam, Sikai Chen | 2025 arXiv / TR Part C vol.185 (2026) 게재 확인 | arXiv:2502.15119 | 저널 논문 | 상 | 최근접 선행 A: VLM이 unsafe 이벤트를 서술형 분석→개인화 시나리오 커리큘럼. taxonomy 없음, 보상 조정은 보고되지 않음 | 활성 |
| S10 | ROAD: Responsibility-Oriented Reward Design (책임 비율 기반 충돌 페널티 스케일링, r=λ×P×{1,0.5,0}) | Yongming Chen 외 8인 | 2025 | arXiv:2505.24317 | arXiv 프리프린트 | 중 | 최근접 선행 B: VLM+LLM+교통법 KG로 사고 책임 분류→페널티 차등 (-20 균일 페널티 비판 원문 확인). 축이 책임 단일 차원, 커리큘럼 없음(고정 2000 시나리오) | 활성 |
| S11 | Reward (Mis)design for Autonomous Driving | W. Bradley Knox 외 | 2023 (Artificial Intelligence) / arXiv 2021 | arXiv:2104.13906 | 저널 논문 | 상 | AD 보상 설계 표준 비판 — 균일/부적절 페널티 문제의 motivation 근거 | 활성 |
| S12 | CAT: Closed-loop Adversarial Training for Safe End-to-End Driving | (확인 예정) | 2023 (CoRL) | arXiv:2310.12432 | 학회 논문(CoRL 2023) | 상 | 실패 주도 시나리오 재샘플링 닫힌 루프 — 커리큘럼 축 선행 | 활성 |
| S13 | CLIC: Continual Driving Policy Optimization with Closed-Loop Individualized Curricula | Niu 외 | 2023/2024 | arXiv:2309.14209 | arXiv 프리프린트 | 중 | 충돌 확률 예측 기반 개별화 시나리오 샘플링 — 난이도 기준 커리큘럼 선행 | 활성 |
| S14 | Automatic Curriculum Learning for Driving Scenarios (원제 전문 확인 예정) | (확인 예정) | 2025 | arXiv:2505.08264 | arXiv 프리프린트 | 중 | 학습잠재력(positive value loss) 기반 시나리오 teacher — 실패 유형 분류 없음 | 활성 |
| S15 | From Attacks to Curricula: Learnability-Guided Adversarial Training | Mei 외 | 2026 | arXiv:2606.14032 | arXiv 프리프린트 | 중 | behavioral fingerprint 기반 learnable 취약점 겨냥 동적 커리큘럼 — taxonomy 없음(초록 기준) | 활성 |
| S16 | BAP-SRL: Bayesian Adaptive Priority Safe RL (원제 전문 확인 예정) | (확인 예정) | 2026 | arXiv:2601.21679 | arXiv 프리프린트 | 중 | 위험 소스별 제약에 베이지안 우선순위 — "유형별 cost 분리" 최근접, 단 제약이 사전 정의 | 활성 |
| S17 | Long and Short-Term Constraints Driven Safe RL for Autonomous Driving (LSTC) | (확인 예정) | 2024 | arXiv:2403.18209 | arXiv 프리프린트 | 중 | 제약의 시간지평 이원화 — multi-constraint 선행 | 활성 |
| S18 | Curse of Rarity for Autonomous Vehicles | Henry X. Liu, Shuo Feng | 2024 (Nature Communications 15:4808) | nature.com/articles/s41467-024-49194-0 | Nature Comms **Comment**(권위지 논평) | 상 | 안전-임계 이벤트 희소성이 근본 병목 — long-tail 문제의식 정식화 (유형 정밀화: audit-c1 C6) | 활성 |
| S19 | Learning Traffic Crashes as Language (CrashLLM) | (확인 예정) | 2024 | arXiv:2406.10789 | arXiv 프리프린트 | 중 | LLM이 14개 충돌 유형·심각도 분류 92%+ — "실패 분류기 실현 가능성" 근거 (분석 전용, RL 없음) | 활성 |
| S20 | CARLA Autonomous Driving Leaderboard — 평가 규정 (유형별 인프랙션 페널티 계수) | CARLA 팀 | 접속 2026-07-12 | leaderboard.carla.org/evaluation_v1_0/ | 공식 문서 | 상 | 평가는 유형별 차등(보행자 0.50, 차량 0.60, 신호 0.70…) — 훈련 보상과의 불일치 훅 | 활성 |
| S21 | Large Reward Models: Generalizable Online Robot Reward Generation with Vision-Language Models | Yanru Wu, Weiduo Yuan, Ang Qi, Vitor Guizilini, Jiageng Mao, Yue Wang | 2026 | arXiv:2603.16065 | arXiv 프리프린트 | 중 | 시드 Tier3 / VLM 온라인 reward generator (process·completion·temporal contrastive 3종 신호) | 활성 |
| S22 | RoboReward: General-Purpose Vision-Language Reward Models for Robotics | Tony Lee, Andrew Wagenmaker, Karl Pertsch, Percy Liang, Sergey Levine, Chelsea Finn | 2026 | arXiv:2601.00675 | arXiv 프리프린트 | 중 | 시드 Tier3 / 범용 로봇 reward model 라인 | 활성 |
| S23 | Robometer: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons | Anthony Liang, Yigit Korkmaz, Jiahui Zhang 외 (총 17인) | 2026 | arXiv:2603.02115 | arXiv 프리프린트 | 중 | 시드 Tier3 / progress+preference 이중 supervision, RBM-1M | 활성 |
| S24 | ReCoVLA: VLM-Guided Reward Compilation for Failure Recovery in Vision-Language-Action Policies | Haodi Hu, Chung-Ta Huang, Jing Liu 외 | 2026 | arXiv:2606.09630 | arXiv 프리프린트 | 중 | 시드 Tier3 / 실패→reward 재구성 최근접 경쟁작 (recovery 지향, 분류→커리큘럼 아님) | 활성 |
| S25 | RoboProcessBench: Benchmarking Process-Aware Understanding in Vision-Language Robotic Manipulation | Dayu Xia, Yue Shi, Yao Mu 외 (총 10인) | 2026 | arXiv:2606.13040 | arXiv 프리프린트 | 중 | 시드 Tier3 / process-aware 평가 (12개 진단 question family, ~58K QA) | 활성 |
| S26 | SARM: Stage-Aware Reward Modeling for Long Horizon Robot Manipulation | Qianzhong Chen, Justin Yu, Mac Schwager, Pieter Abbeel 외 (Stanford·UC Berkeley) | 2025 / ICLR 2026 poster | arXiv:2509.25358 | 학회 논문(ICLR 2026) | 상 | 시드 Tier3 / stage 단위 reward 라인 선행 | 활성 |
| S27 | SARM2: Multi-Task Stage Aware Reward Modeling for Self Improving Robotic Manipulation | Qianzhong Chen, Hau Zheng, Justin Yu 외 (총 11인) | 2026 | arXiv:2606.10305 | arXiv 프리프린트 (학회 게재 표기 없음) | 중 | 시드 Tier3 / SARM 후속, multi-gate MoE + self-improvement | 활성 |
| S28 | World Models as an Intermediary between Agents and the Real World | Sherry Yang (Mengjiao Yang) | 2026 / ICML 2026 position | arXiv:2602.00785 | 포지션 페이퍼(ICML 2026) | 상 | 시드 Tier2 / 고비용 도메인에서 world model 중간층 — 시뮬레이션 기반 검증 논거 | 활성 |
| S29 | Compositional Behavioral Semantics for State Abstraction in Reinforcement Learning | Yivan Zhang (UTokyo/RIKEN AIP), Ziyan Luo (Mila/McGill), Manuel Baltieri (Araya) | 2026 / ICML 2026 | arXiv:2606.25357 | 학회 논문(ICML 2026) | 상 | 시드 Tier2 / 시드 제목의 "and Metrics"는 오기 — subtask/추상화 정당화 이론 배경 | 활성 |
| S30 | MetaDrive: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning | Q. Li, Z. Peng, L. Feng, Q. Zhang, Z. Xue, B. Zhou | 2022/2023 (IEEE TPAMI 45권) | arXiv:2109.12674 | 저널 논문 | 상 | 주 실험 환경 — SafeMetaDriveEnv(스텝당 cost+1, cost limit=1), PPO-Lag/SAC-Lag/CPO 공식 비교표, train/test 50/50 맵 분리 | 활성 |
| S31 | Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving | X. Jia, Z. Yang, Q. Li, Z. Zhang, J. Yan | 2024 (NeurIPS D&B) | arXiv:2406.03877 | 학회 논문 | 상 | 실패 taxonomy 실증 근거 — 44개 시나리오 × 5능력(Merging/Overtaking/EmergencyBrake/GiveWay/TrafficSign) 분류, DS·SR 지표 | 활성 |
| S32 | SafeBench: A Benchmarking Platform for Safety Evaluation of Autonomous Vehicles | C. Xu, W. Ding 외 (B. Li, D. Zhao 그룹) | 2022 (NeurIPS D&B) | arXiv:2206.09682 | 학회 논문 | 상 | NHTSA pre-crash 기반 8개 안전 위기 시나리오 유형 — taxonomy 근거 + RL 에이전트(DDPG/SAC/TD3/PPO) 평가표 | 활성 |
| S33 | Think2Drive: Efficient Reinforcement Learning by Thinking with Latent World Model for Autonomous Driving (in CARLA-v2) | Q. Li, X. Jia, S. Wang, J. Yan | 2024 (ECCV) | arXiv:2402.16720 | 학회 논문 | 상 | CARLA v2에서 RL 실증(A6000 3일, 39개 시나리오) — CARLA RL 비용 근거, world model 활용 | 활성 |
| S34 | nuPlan: A Closed-Loop ML-Based Planning Benchmark for Autonomous Vehicles | H. Caesar 외 (Motional) | 2021 (CVPR ADP3 워크숍) | arXiv:2106.11810 | 벤치마크 논문 | 상 | 70+ 시나리오 타입 자동 태깅, CLS 곱셈 게이트 지표 — 유형별 평가의 또 다른 실례 | 활성 |
| S35 | SafeRL-Kit: Evaluating Efficient Reinforcement Learning Methods for Safe Autonomous Driving | L. Zhang 외 | 2022 (ICML SL4AD 워크숍) | arXiv:2206.08528 | 워크숍 논문 | 중 | AD용 Safe RL 툴킷(Safety Layer, Recovery RL, off-policy Lag 등) — 평가 시뮬레이터명은 본문 확인 필요 | 활성 |
| S36 | DriveLM: Driving with Graph Visual Question Answering | OpenDriveLab | 2024 (ECCV Oral) | arXiv:2312.14150 | 학회 논문 | 상 | 주행 장면의 VLM 구조화 서술/추론 실현 가능성 근거 (DriveLM-nuScenes 360k QA, DriveLM-CARLA) | 활성 |
| S37 | Automated Evaluation of Large Vision-Language Models on Self-Driving Corner Cases (CODA-LM) | Kai Chen 외 13인 | 2025 (WACV 게재 확인) | arXiv:2404.10595 | 학회 논문 | 상 | 실세계 코너케이스 9,768장면 — VLM의 실패 장면 기술·분류 가능성 직접 근거 | 활성 |
| S38 | Are VLMs Ready for Autonomous Driving? An Empirical Study from the Reliability, Data, and Metric Perspectives (DriveBench) | Shaoyuan Xie, Lingdong Kong 외 | 2025 (ICCV 게재 — GitHub·학회 사이트 교차 확인) | arXiv:2501.04003 | 학회 논문 | 상 | VLM이 시각 근거 없이 그럴듯한 답 생성·손상 민감 — VLM 분류기 신뢰성 한계(Limitations 인용) | 활성 |
| S39 | VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework for Safe Autonomous Driving | (확인 예정) | 2024 | arXiv:2412.15544 | arXiv 프리프린트 | 중 | VLM을 CARLA RL의 보상 신호로 쓴 선례 | 활성 |
| S40 | Seeing Before Colliding: Anticipatory Safe RL with Frozen Vision-Language Models | S. Tetteh, C. Fleming | 2026 | arXiv:2606.11266 | arXiv 프리프린트 | 중 | 최근접 경쟁작 C: frozen VLM의 사전(anticipatory) 위험 cost + 제약 RL, MetaDrive 파국 이벤트 41%→26% — 우리(사후 분류→가중·커리큘럼)와 메커니즘 구분 필요 | 활성 |
| S41 | ScenarioNet: Open-Source Platform for Large-Scale Traffic Scenario Simulation and Modeling | Q. Li 외 (MetaDrive 팀) | 2023 (NeurIPS D&B) | github.com/metadriverse/scenarionet | 학회 논문 | 상 | Waymo·nuScenes·nuPlan 실주행 시나리오를 MetaDrive로 임포트 — long-tail 실데이터 확장 경로 | 활성 |
| S42 | Unleashing VLA Potentials in Autonomous Driving via Explicit Learning from Failures | Yuechen Luo, Qimao Chen, Fang Li, Shaoqing Xu 외 (총 8인) | 2026 (v1 03-01) | arXiv:2603.01063 | arXiv 프리프린트 | 중 | **최위험 경쟁작**: 실패를 3범주(planning/reasoning/execution)로 진단→교정 샘플(샘플 수준) RL 재주입(NAVSIM SOTA). 유형별 cost 가중·시나리오 수준 커리큘럼 없음, VLA 파인튜닝 맥락 — 정면 구분 필수 | 활성 |
| S43 | SERA: From Failures to Fixes — LLM-Driven Scenario Repair for Self-Evolving Autonomous Driving | (확인 예정) | 2025 | arXiv:2505.22067 | arXiv 프리프린트 | 중 | 경쟁작: LLM 실패 패턴 분석→시나리오 뱅크 검색·표적 파인튜닝. taxonomy·reward 조정 없음, RL 아님 | 활성 |
| S44 | Auto MC-Reward: Automated Dense Reward Design with Large Language Models | (확인 예정) | 2024 (CVPR) | openaccess.thecvf.com (CVPR 2024) | 학회 논문 | 상 | 인접: LLM Trajectory Analyzer가 실패 분석→보상 코드 반복 재작성 (Minecraft) — "가중 적응"이 아닌 "코드 재작성" | 활성 |
| S45 | When LLM Reward Design Fails: Diagnostic-Driven Refinement for Sparse Structured RL | (확인 예정) | 2026 | arXiv:2605.28918 | arXiv 프리프린트 | 중 | 인접: failure-mode taxonomy 기반 진단→보상 수정 — 단 taxonomy 대상이 보상 설계 결함(에이전트 실패 아님), MiniGrid/MuJoCo | 활성 |
| S46 | IROS 2026 공식 — 개최 정보·워크숍 목록 (86개, Safe World Models/PPNIV/AI Meets Autonomy/HEAI 등) | IEEE/RSJ | 접속 2026-07-12 | 2026.ieee-iros.org | 공식 문서 | 상 | 타깃 워크숍 실존 근거: Pittsburgh 2026-09-27~10-01, 워크숍 채택 통보 6/16 완료, 개별 CFP 마감 8월말~9월초 예상(2025 전례) | 활성 |
| S47 | Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous Driving (원제 §I에서 균일 페널티 비합리 사례 확인) | (저자 확인 예정 — audit-c1 C9) | 2025 | arXiv:2505.06737 | arXiv 프리프린트 | 중 | 균일 페널티의 비합리 행동 사례: 대기 누적 페널티 > 충돌 페널티 → "충돌 선택" (§I 원문 확인, audit-c1) | 활성 |

## 검증 메모 (등록 시점 확인 사항)

- **[S01] 2차 정밀 검증 (2026-07-12, 전수 검증 에이전트)**: 시드의 "충돌률 27% 상대 감소"는 그대로 인용 금지.
  ① 27%는 ICML 2026 카메라레디 초록의 "27% relative reduction in collision rate **weighted by L2 error**"
  (Table 1의 L2·Col 결합 지표, LAW 0.15→0.11) 기준. ② **순수 평균 충돌률 기준은 18%** (v1 초록 명시,
  LAW 0.22%→0.18%; 참고 UniAD† 0.31%, VAD† 0.22%). ③ arXiv v2 본문에는 백분율 주장 없이 표만 존재.
  → 논문 인용 시: "≈18% relative reduction in average collision rate (0.22%→0.18% vs LAW)" `[단일출처-S01]`
  (태그 정정: audit-c1 C1 — 원문 대조 확인은 됐으나 독립 출처는 1개).
- **[S09~S20] 등록 근거 (2026-07-12, 갭 분석 에이전트)**: 링크 실접속 기반 조사로 등록. "(확인 예정)"
  표기 항목(원제 전문·저자)은 CROSSCHECK 페이즈 스팟체크 대상. 갭 진단 결론: "이산 실패 taxonomy를
  공통 축으로 reward shaping과 커리큘럼을 동시 조건화하는 닫힌 루프"는 7종 검색어로 미발견 —
  최근접은 S09(서술형 분석→커리큘럼, reward 무관)와 S10(책임 단일축→페널티, 커리큘럼 무관).
- **[S21~S29] 등록 근거 (2026-07-12, 시드 전수 검증 에이전트)**: 14건 전수 실존 확인 완료. 특기:
  S25 "subtask 단위 평가"는 부정확(12개 진단 question family 기반 QA 평가가 정확), S27은 프리프린트,
  S29 제목에 "and Metrics" 없음 (시드 오기 교정).

- **[S01]** arXiv 초록·ICML 포스터 페이지로 실존 확인 (2026-07-12). 시드(안중현.md)의
  "nuScenes 충돌률 27% 상대 감소" 수치는 **초록에 없음** — 원문 본문 확인 전까지 `[미검증]` 유지.
  초록의 주장: "consistently improves robustness over strong IL-based baselines",
  특히 cross-city generalization과 long-tail 시나리오에서 큰 이득. 코드: github.com/SEU-zxj/CoIRL-AD.
- **[S02]** ICML 2026 포스터 페이지로 실존 확인 (2026-07-12). human-in-the-loop 잔차(residual) RL +
  affordance-guided reward + force-control feedback, 6개 contact-rich task에서 평가.
  arXiv 버전은 검색에서 못 찾음 — 인용은 ICML 포스터 기준.
- **[S03]** arXiv 페이지로 실존 확인 (2026-07-12). ICML 2026 position track **spotlight** 채택 명시.
  시드에 적힌 통칭 "bad robot data"와 달리 실제 제목은 "Bad **Behavior** Data" — 인용 시 실제 제목 사용.
  핵심 주장: 성공 데이터 편중이 unsafe interaction·shortcut 과보상을 낳고, 실패(negative) 데이터
  노출이 인간 선호 정렬을 개선.
- **[S04]** arXiv 초록으로 실존 확인 (2026-07-12). v1 2026-01-12 제출. 시드의 정식 명칭과 달리
  부제까지 포함하면 "Reliable Offline-to-Online RL with Self-Recovery for **Real-World Manipulation**"
  — 도메인이 자율주행이 아니라 **manipulation**임에 유의 (related work 구분 시 도메인 차이도 언급 가능).
  시드 수치 "실패 73.1% 감소"는 **초록에서 확인됨**: "IR(intervention-required) failures 73.1% 감소,
  성능 평균 11.3% 향상" → `[단일출처-S04]`로 승격 가능. FailureBench·world-model safety critic·
  offline recovery policy 모두 초록에서 확인. 학회 채택 여부는 미확인(arXiv만) → 신뢰도 '중'.
- **[S05]** arXiv 초록 + ICML 2026 포스터 페이지로 실존 확인 (2026-07-12). v2 2026-07-02.
  초록 원문: "reinforcement learning with verifiable rewards (CaP-RL) improves success rates and
  transfers from sim2real with minimal gap". CaP-RL은 별도 논문이 아니라 CaP-X 프레임워크 내 구성요소.
  training-free 앙상블 CaP-Agent0도 포함. 저자 16명 전체 목록은 arXiv 페이지 참조.
- **[S06]** arXiv 페이지로 실존 확인 (2026-07-12). ICML 2026 채택. 핵심: reward model 정확도와
  최적점의 flatness 간 이론적 연결 → gradient regularization으로 flat한 영역으로 유도해 reward
  hacking 방지. finite-difference 기반 효율적 GR 추정 제안. 시드의 "RIKEN AIP" 소속은 Sugiyama·
  Ishida 기준으로 정합.
- **[S07]** arXiv 초록 + ICML 2026 포스터 페이지 + 프로젝트 페이지(ucla-mobility.github.io)로 실존
  확인 (2026-07-12). v2 2026-05-29. 핵심: "semantic inference is inherently delayed relative to
  real-time action" — delayed semantic-control interface(지연된 semantic state + latency metadata를
  action 생성의 조건으로)와 fast action expert / slow reasoning VLM의 dual-system 설계.
  multi-second 지연 하에서도 실시간 제어 유지 주장. 시드의 latency 문제의식과 정확히 일치.
- **[S08]** arXiv + ICLR 2026 채택(USC Viterbi 뉴스 교차 확인)으로 실존 확인 (2026-07-12).
  **시드의 "ReCouPLe"는 프레임워크 이름이고 논문 제목은 "Causally Robust Reward Learning from
  Reason-Augmented Preference Feedback"** — 인용 시 실제 제목 사용. 핵심: 선호 기반 reward의
  spurious feature 의존(causal confusion)을 자연어 rationale을 embedding 투영축으로 삼아 보정,
  rationale 공유로 태스크 간 전이. 분포 이동 하 reward 정확도 최대 1.5배, novel task 정책 성능 2배
  주장(초록 수치, 원문 본문 미확인 → 수치 인용 시 `[단일출처-S08]`).
