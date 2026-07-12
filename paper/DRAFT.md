# Failure Taxonomy as a Learning Signal: Class-Conditioned Cost Adaptation and Curriculum for Safe RL Autonomous Driving

**Author: NuRiLab**

## Abstract

Reinforcement learning (RL) for autonomous driving typically aggregates all failures into one scalar penalty or cost, while standard evaluation protocols already weight failure types differently. Under this mismatch, frequent failure classes dominate the learning signal and rare, high-severity classes are starved. We propose FT-CoCA, a constrained-RL framework that treats a discrete failure taxonomy as a first-class learning signal: (i) per-class Lagrangian multipliers with class-specific cost budgets adapt optimization pressure online, and (ii) a class-quota curriculum re-allocates scenario sampling using the same per-class failure statistics. We state three falsifiable hypotheses — selective rare-class failure reduction, a better worst-class safety profile at equal total budget, and the necessity of bounded adaptation — and specify a simulation protocol on safety-oriented MetaDrive environments, including reward-hacking and stability defenses.

## I. Introduction

Safety-critical failures in autonomous driving are rare by construction: the events that matter most occupy a vanishing fraction of driving experience, and this rarity has been argued to be the fundamental bottleneck for learning-based safety [S18]†. RL pipelines for driving compound the problem through how they encode failure. The dominant practice is a uniform terminal penalty or a single scalar cost channel: MetaDrive's safe-driving benchmark counts every crash step as one unit of cost regardless of what was hit [S30]†, and published driving reward functions have been shown to fail basic sanity checks, with poorly calibrated trial–penalty trade-offs [S11]†. Under a uniform penalty, frequent failure classes dominate the gradient signal while rare, high-severity classes — precisely those that safety certification cares about — receive almost none (P1). The pathology is concrete: under one common reward configuration, accumulated waiting penalties can exceed the collision penalty, so the learned policy prefers to crash [S47]†.

The mismatch becomes explicit when training signals are compared with evaluation protocols (P2). The CARLA Leaderboard multiplies a route's score by type-specific infraction coefficients — 0.50 for hitting a pedestrian, 0.60 for a vehicle, 0.70 for running a red light [S20][S31] — and nuPlan's closed-loop score gates on at-fault collisions [S34]†. Evaluation already treats failure types as differentiated, first-class objects; the training cost that RL optimizes does not. Policies are therefore optimized against a coarser objective than the one they are certified by.

Pieces of a remedy exist, but only as halves (P3). Curriculum methods re-sample scenarios where the agent fails — via adversarial generation [S12], predicted collision probability [S13], learning potential [S14], or vision-language-model (VLM) descriptions of unsafe events [S09] — but leave the cost function untouched: revisiting a scenario does not change the optimization pressure inside it. Conversely, weighting methods differentiate the penalty — by accident responsibility [S10] or via multiple pre-defined constraint channels [S16][S17] — but keep the data distribution fixed and the channel structure hand-designed. Recent failure-driven adaptation re-injects corrected samples [S42] or repaired scenarios [S43] at the sample level. In a gap analysis spanning 12 search queries across two independent literature sweeps, we found no driving or embodied-RL method in which an explicit discrete failure taxonomy drives both per-class cost adaptation and scenario-level curriculum in one loop.

We propose FT-CoCA (Failure-Taxonomy-conditioned Cost adaptation and Curriculum Allocation), which treats the failure taxonomy as a first-class learning signal in constrained RL. Scenarios are tagged with discrete failure classes drawn from existing benchmark taxonomies [S31][S32]. The framework maintains (i) one cost channel per class with class-specific budgets d_c, whose Lagrangian multipliers λ_c adapt online to per-class violations, and (ii) a class-quota scenario sampler whose quotas track the same per-class failure statistics. One classification statistic thus reshapes both where optimization pressure is applied and which data the policy sees — closing the loop that prior work leaves half-open. Because adaptation itself introduces risks — non-stationarity, multiplier oscillation driven by rare-class estimation noise, and reward hacking of adaptive signals [S06][S03] — we treat bounded adaptation (multiplier clipping, confidence-gated updates) as part of the design rather than an afterthought (P4).

We state three falsifiable hypotheses. (H1) Class-conditioned cost adaptation plus class-quota curriculum selectively reduces rare-class failure rates relative to uniform-penalty Lagrangian RL, without significant loss of overall success rate. (H2) At equal total cost budget, taxonomy-induced multiple constraints achieve a better worst-class safety profile than a single aggregate constraint. (H3) Unbounded per-class adaptation is unstable, and bounded updates mitigate this. Our contributions are: a formulation of the evaluation–training failure-weighting mismatch; the FT-CoCA closed loop; and a simulation protocol on safety-oriented MetaDrive [S30] with class-structured scenarios, including explicit falsification conditions for each hypothesis.

*† Dagger-marked claims and figures rest on a single primary source (the cited work's own text or documentation): we verified them against the original, but could not corroborate them independently.*

## II. Related Work

**Failure-aware learning in embodied RL.** Failure-Aware RL (FARL) [S04] is the nearest name but a different program: it benchmarks failures of real-world *manipulation* policies and learns a world-model safety critic with an offline recovery policy, reporting a 73.1% reduction in intervention-required failures† — a single failure category, treated as something to avoid and recover from. We instead treat a multi-category failure taxonomy as a signal that restructures the cost function and the data distribution for driving. ReCoVLA [S24] compiles VLM-guided rewards to recover vision-language-action (VLA) manipulation policies from failures; recovery, not classification-conditioned constraint adaptation, is its goal. Unleashing-VLA [S42] diagnoses driving failures into three categories (planning/reasoning/execution) and re-injects corrected samples into VLA fine-tuning — sample-level, score-maximizing correction — whereas FT-CoCA operates at the scenario level with class quotas and adapts the constraint structure of the objective (constraint satisfaction rather than score maximization). SERA [S43] uses LLM failure analysis to retrieve and repair scenarios for fine-tuning, outside any RL training loop. A recent position paper argues embodied reward models need failure ("bad behavior") data to avoid over-rewarding unsafe behavior [S03]†.

**Reward design and adaptation for driving.** Knox et al. catalog how published driving rewards fail sanity checks [S11]†. ROAD [S10] scales collision penalties by an accident-responsibility ratio — a single responsibility axis with a fixed scenario set and no curriculum; our weighting is multi-axis, adapted online, and coupled to sampling. Seeing Before Colliding [S40] uses a frozen VLM to supply *anticipatory* risk costs before failures occur; FT-CoCA adapts from *post-failure* classification statistics and uses no VLM in training. Auto MC-Reward [S44] and diagnostic-driven reward refinement [S45] let an LLM rewrite reward code when the reward design itself is flawed; we adapt a weight vector within a fixed, auditable cost structure in response to agent failures, not design bugs.

**Constrained RL with multiple constraints.** Lagrangian methods are the standard safe-RL baselines in driving simulators [S30]. LSTC [S17] separates constraints by time horizon; BAP-SRL [S16] gates risk-source-specific constraints with Bayesian priorities. In both, the channel structure is fixed a priori; in FT-CoCA the taxonomy defines the channels, online failure statistics adapt them, and the same statistics drive the curriculum.

**Curriculum over driving scenarios.** CAT [S12] re-samples adversarial scenarios in a closed loop; CLIC [S13] individualizes curricula by predicted collision probability; scenario teachers can also rank by learning potential [S14]. CurricuVLM [S09] turns free-form VLM descriptions of unsafe events into personalized scenario generation, with no reported reward adjustment. All of these adjust what the agent sees, not what each failure type costs, and none conditions on a discrete, auditable failure taxonomy.

**Learned reward models.** SARM and SARM2 [S26][S27] condition reward models on task *stages* for long-horizon manipulation — stages, not failure classes, and without safety constraints. LRM [S21], with RoboReward [S22] and Robometer [S23], adapts VLMs into general-purpose online reward generators. FT-CoCA learns no reward model and uses no VLM: it is state-based constrained RL whose cost structure is conditioned on an explicit taxonomy — auditable, and unaffected by the reliability concerns documented for driving VLMs [S38]. ReCouPLe [S08] grounds preference-reward causality in natural-language rationales; our taxonomy plays an analogous role as a structured semantic signal that keeps cost attribution causal and auditable. Finally, long-tail scenarios remain where recent driving RL locates its gains [S01], motivating explicit conditioning on the tail.

## III. Problem Formulation

*(to be written — next iteration)*

## IV. Proposed Hypothesis & Method

*(to be written — next iteration)*

## V. Experimental Design

*(to be written — next iteration)*

## VI. Limitations & Safety Discussion

*(to be written — next iteration)*

## VII. Conclusion

*(to be written — next iteration)*

## References

*(Source IDs [S##] map to `research/SOURCES.md`. Entries whose full bibliographic details are still unconfirmed there are marked ‡ and will be finalized before submission; titles are as registered, anchored by arXiv ID.)*

- [S01] X. Zheng et al., "CoIRL-AD: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving," ICML 2026 poster; arXiv:2510.12560.
- [S03] R. Tian, Y. Wu, A. Bajcsy, "Position: Good Embodied Reward Models Need Bad Behavior Data," ICML 2026 position track spotlight; arXiv:2606.01036.
- [S04] H. Li et al., "Failure-Aware RL: Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation," arXiv:2601.07821, 2026.
- [S06] J. Ackermann, M. Noukhovitch, T. Ishida, M. Sugiyama, "Gradient Regularization Mitigates Reward Hacking in RLHF and Verifiable Rewards," ICML 2026; arXiv:2602.18037.
- [S08] M. Hwang, Y. Korkmaz, D. Seita, E. Bıyık, "Causally Robust Reward Learning from Reason-Augmented Preference Feedback," ICLR 2026; arXiv:2603.04861.
- [S09] Z. Sheng et al., "CurricuVLM: Towards Safe Autonomous Driving via Personalized Safety-Critical Curriculum Learning with Vision-Language Models," Transportation Research Part C, vol. 185, 2026; arXiv:2502.15119.
- [S10] Y. Chen et al., "ROAD: Responsibility-Oriented Reward Design," arXiv:2505.24317, 2025.
- [S11] W. B. Knox et al., "Reward (Mis)design for Autonomous Driving," Artificial Intelligence, 2023; arXiv:2104.13906.
- [S12] ‡ "CAT: Closed-loop Adversarial Training for Safe End-to-End Driving," CoRL 2023; arXiv:2310.12432.
- [S13] Niu et al., "CLIC: Continual Driving Policy Optimization with Closed-Loop Individualized Curricula," arXiv:2309.14209.
- [S14] ‡ "Automatic Curriculum Learning for Driving Scenarios," arXiv:2505.08264, 2025.
- [S16] ‡ "BAP-SRL: Bayesian Adaptive Priority Safe Reinforcement Learning," arXiv:2601.21679, 2026.
- [S17] ‡ "Long and Short-Term Constraints Driven Safe Reinforcement Learning for Autonomous Driving (LSTC)," arXiv:2403.18209, 2024.
- [S18] H. X. Liu, S. Feng, "Curse of Rarity for Autonomous Vehicles," Nature Communications 15:4808, 2024 (Comment).
- [S20] CARLA Team, "CARLA Autonomous Driving Leaderboard — Evaluation and Metrics," leaderboard.carla.org/evaluation_v1_0/ (accessed 2026-07-12).
- [S21] Y. Wu et al., "Large Reward Models: Generalizable Online Robot Reward Generation with Vision-Language Models," arXiv:2603.16065, 2026.
- [S22] T. Lee et al., "RoboReward: General-Purpose Vision-Language Reward Models for Robotics," arXiv:2601.00675, 2026.
- [S23] A. Liang et al., "Robometer: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons," arXiv:2603.02115, 2026.
- [S24] H. Hu et al., "ReCoVLA: VLM-Guided Reward Compilation for Failure Recovery in Vision-Language-Action Policies," arXiv:2606.09630, 2026.
- [S26] Q. Chen et al., "SARM: Stage-Aware Reward Modeling for Long Horizon Robot Manipulation," ICLR 2026; arXiv:2509.25358.
- [S27] Q. Chen et al., "SARM2: Multi-Task Stage Aware Reward Modeling for Self Improving Robotic Manipulation," arXiv:2606.10305, 2026.
- [S30] Q. Li et al., "MetaDrive: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning," IEEE TPAMI, vol. 45, 2023; arXiv:2109.12674.
- [S31] X. Jia et al., "Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving," NeurIPS D&B 2024; arXiv:2406.03877.
- [S32] C. Xu, W. Ding et al., "SafeBench: A Benchmarking Platform for Safety Evaluation of Autonomous Vehicles," NeurIPS D&B 2022; arXiv:2206.09682.
- [S34] H. Caesar et al., "nuPlan: A Closed-Loop ML-Based Planning Benchmark for Autonomous Vehicles," CVPR ADP3 Workshop, 2021; arXiv:2106.11810.
- [S38] S. Xie, L. Kong et al., "Are VLMs Ready for Autonomous Driving? An Empirical Study from the Reliability, Data, and Metric Perspectives (DriveBench)," ICCV 2025; arXiv:2501.04003.
- [S40] S. Tetteh, C. Fleming, "Seeing Before Colliding: Anticipatory Safe RL with Frozen Vision-Language Models," arXiv:2606.11266, 2026.
- [S42] Y. Luo et al., "Unleashing VLA Potentials in Autonomous Driving via Explicit Learning from Failures," arXiv:2603.01063, 2026.
- [S43] ‡ "SERA: From Failures to Fixes — LLM-Driven Scenario Repair for Self-Evolving Autonomous Driving," arXiv:2505.22067, 2025.
- [S44] ‡ "Auto MC-Reward: Automated Dense Reward Design with Large Language Models," CVPR 2024.
- [S45] ‡ "When LLM Reward Design Fails: Diagnostic-Driven Refinement for Sparse Structured RL," arXiv:2605.28918, 2026.
- [S47] ‡ "Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous Driving," arXiv:2505.06737, 2025.

## Word Count

*(단어 수는 섹션 텍스트 전체 기준 — 측정치는 작성 회차마다 갱신)*

| 섹션 | 실측 | 예산 | 상태 |
|---|---|---|---|
| Title + Abstract | 143 (제목 블록 19 + 초록 124) | 150 | OK |
| I. Introduction | 633 (각주 포함) | 650 | OK |
| II. Related Work | 547 | 550 | OK |
| III~VII | 미작성 | — | 다음 회차 |

측정 방법: 섹션 본문 전체(인용 태그·각주 포함)를 공백 기준 분할, PowerShell `Measure-Object -Word` (2026-07-12).
