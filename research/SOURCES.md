# 출처 대장 (append-only — 재번호·삭제 금지, 잘못된 항목은 상태를 '폐기'로)

등록 규칙: `harness/rules/RESEARCH_RULES.md`. 등록된 소스만 `[S##]`로 인용 가능.

| ID | 제목 | 저자/기관 | 연도 | 링크/arXiv | 유형 | 신뢰도 | 관련 | 상태 |
|---|---|---|---|---|---|---|---|---|
| S01 | CoIRL-AD: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving | Xiaoji Zheng, Ziyuan Yang, Yanhao Chen, Yuhang Peng, Yuanrong Tang, Gengyuan Liu, Bokui Chen, Jiangtao Gong | 2025 (arXiv v1) / ICML 2026 poster | arXiv:2510.12560, https://icml.cc/virtual/2026/poster/62362 | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / A2·A4 / long-tail reward signal 보완 | 활성 |
| S02 | Focus-Then-Contact: Speeding Up Robotic Contact-Rich Task Learning with Affordance-Guided Real-World Residual Reinforcement Learning | Guanren Qiao, Ruixiang Ouyang, Sheng Xu, Ruixing Jin, Yueci Deng, Yunxin Tai, Kui Jia, Guiliang Liu | 2026 (ICML poster) | https://icml.cc/virtual/2026/poster/66289 (arXiv ID 미확인) | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / semantic 영역 → reward 유도, 방법론 비교 기준 | 활성 |
| S03 | Position: Good Embodied Reward Models Need Bad Behavior Data | Ran Tian, Yilin Wu, Andrea Bajcsy (CMU) | 2026 | arXiv:2606.01036 | position paper (ICML 2026 position track spotlight) | 상 | 시드 Tier1 / 실패 데이터 → reward model 정렬, motivation 논거 | 활성 |
| S04 | Failure-Aware RL: Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation (FARL) | Huanyu Li, Kun Lei, Sheng Zang, Kaizhe Hu, Yongyuan Liang, Bo An, Xiaoli Li, Huazhe Xu | 2026 | arXiv:2601.07821 | arXiv 프리프린트 | 중 | 시드 Tier3 / related work 구분 의무 대상 (실패 회피·복구 vs 우리: 실패 분류→커리큘럼) | 활성 |
| S05 | CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation (CaP-RL 포함) | Letian Fu, Justin Yu, Karim El-Refai 외 13명 (Fei-Fei Li, Yuke Zhu, Ken Goldberg, Linxi Fan 포함) | 2026 | arXiv:2603.22435, https://icml.cc/virtual/2026/poster/66369 | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / verifiable reward(RLVR)→manipulation, reward 설계 근거 | 활성 |
| S06 | Gradient Regularization Prevents Reward Hacking in Reinforcement Learning from Human Feedback and Verifiable Rewards | Johannes Ackermann, Michael Noukhovitch, Takashi Ishida, Masashi Sugiyama (RIKEN AIP) | 2026 | arXiv:2602.18037 | 학회 논문(ICML 2026) | 상 | 시드 Tier2 / adaptive reward 스킴의 reward hacking 방어 레퍼런스 | 활성 |
| S07 | TIC-VLA: A Think-in-Control Vision-Language-Action Model for Robot Navigation in Dynamic Environments | Zhiyu Huang, Yun Zhang, Johnson Liu, Rui Song, Chen Tang, Jiaqi Ma (UCLA Mobility Lab) | 2026 | arXiv:2602.02459, https://icml.cc/virtual/2026/poster/65809 | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier2 / semantic inference latency — VLM 실패 분류의 온라인 확장 시 지연 문제 | 활성 |
| S08 | Causally Robust Reward Learning from Reason-Augmented Preference Feedback (ReCouPLe) | Minjune Hwang, Yigit Korkmaz, Daniel Seita, Erdem Bıyık (USC) | 2026 | arXiv:2603.04861 | 학회 논문(ICLR 2026) | 상 | 시드 Tier3 / 자연어 rationale로 reward의 causal confusion 보정 — 워크숍 스토리 프레이밍 접속점 | 활성 |

## 검증 메모 (등록 시점 확인 사항)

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
