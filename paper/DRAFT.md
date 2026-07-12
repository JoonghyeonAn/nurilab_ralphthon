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

We adopt the constrained-MDP (CMDP) setting standard for safe RL in driving simulators [S30]. A CMDP extends an MDP with a cost function and a budget: a policy π maximizes the expected return J_r(π) subject to J_c(π) ≤ d. In the dominant instantiation the cost is a single scalar channel that aggregates heterogeneous failures: MetaDrive's safe-driving suite, for example, adds one unit of cost per crash step regardless of what was hit [S30]†.

**Failure taxonomy.** Let C = {1, …, k} denote a discrete set of failure classes. We do not invent a taxonomy: operational scenario classifications already exist in driving benchmarks. Bench2Drive groups 44 scenarios into five ability groups — Merging, Overtaking, Emergency Brake, Give Way, Traffic Sign [S31]† — and SafeBench derives eight safety-critical scenario types from NHTSA pre-crash typology [S32]†. Each training scenario carries a class label from such a taxonomy; as a first approximation, whose limits Section VI discusses, a failure inherits the class of the scenario in which it occurs. For a policy π, let ρ_c(π) be its class-c failure rate and J_c(π) its expected class-c cost, so the aggregate cost is J(π) = Σ_c J_c(π).

**The mismatch (P1, P2).** Training constrains only the aggregate J(π) against one budget d; evaluation, as Section I documents, weights failure classes differently [S20][S34]. Two pathologies follow. First (P1), the gradient contribution of class c scales with its empirical frequency, so rare, high-severity classes are starved of learning signal — exactly the classes whose rarity is the certification bottleneck [S18]†. Second (P2), an aggregate constraint is indifferent to the composition of its violations: total cost can satisfy the budget while violations redistribute toward the most severe class, an outcome that class-weighted evaluation penalizes but class-blind training cannot detect.

**The gap (P3) and the risk (P4).** Existing remedies touch one side each (P3): curricula change which scenarios are sampled but not the optimization pressure inside them [S09][S12][S13][S14]; weighting schemes change the penalty but keep the data distribution fixed and the channel structure hand-designed [S10][S16][S17]. We ask whether one per-class failure statistic can drive both. Any such scheme must also control the risk it introduces (P4): adapting weights online makes the effective objective non-stationary, and rare-class statistics are noisy, so unbounded adaptation can oscillate or be gamed [S06][S03].

**Problem statement.** Given a CMDP with a k-class failure taxonomy and total cost budget d, learn a policy that (i) reduces rare-class failure rates relative to class-blind training at comparable overall success (P1), (ii) achieves a better worst-class profile max_c ρ_c than a single aggregate constraint at equal total budget Σ_c d_c = d (P2), and (iii) keeps its adaptation dynamics bounded by design (P4) — using per-class failure statistics as the single signal that drives both the cost structure and the data distribution (P3).

## IV. Proposed Hypothesis & Method

FT-CoCA closes the loop that Section III leaves open: one per-class failure statistic reshapes both the cost structure — where optimization pressure is applied — and the scenario distribution — which data the policy sees. The loop is: tag each scenario with its failure class, maintain windowed per-class failure statistics, adapt per-class multipliers against per-class budgets, and re-allocate scenario sampling quotas from the same statistics.

**Class-conditioned cost adaptation.** We split the single cost channel into k channels, one per class, each with budget d_c, Σ_c d_c = d. The objective is the standard Lagrangian relaxation max_π min_{λ≥0} J_r(π) − Σ_c λ_c (J_c(π) − d_c), optimized primal–dual: the policy ascends the current Lagrangian while each multiplier tracks the observed violation of its own channel, λ_c ← [λ_c + η_λ(Ĵ_c − d_c)]_+. Multiplier adaptation is textbook Lagrangian machinery, validated as the standard safe-RL baseline in our target environment [S30]; multi-channel constraints are likewise precedented, with channels split by time horizon [S17] or by hand-specified risk sources under Bayesian priorities [S16]. What changes is who defines the channels: the failure taxonomy does, with k = 5–8 in our instantiation (Section V), and no channel is hand-designed. How the total budget is allocated across classes — uniform versus severity-proportional using evaluation coefficients [S20] — is treated as an explicit experimental variable rather than fixed by fiat.

**Class-quota curriculum.** The same statistics drive sampling. Let f̂_c be the smoothed failure rate of class c over a sliding window of recent episodes. The scenario sampler draws class c with probability q_c = (1−ε)·f̂_c/Σ_{c′} f̂_{c′} + ε/k: failure-proportional, with a uniform mixing floor ε that keeps every class present in the curriculum. The conditioning variable distinguishes this from difficulty- and potential-based curricula [S13][S14]: quotas track a discrete, auditable failure class rather than a scalar difficulty estimate. A rare class whose failures persist therefore receives more optimization pressure (via λ_c) and more data (via q_c) simultaneously — the two halves that prior work applies separately (P3).

**Bounded adaptation.** Adaptation introduces the risks of P4. The estimates Ĵ_c and f̂_c have the highest variance for exactly the rare classes we care about; unbounded updates can amplify that noise into multiplier runaway or quota oscillation, and adaptive reward signals are a documented target of reward hacking, with defenses actively studied in RLHF-style settings [S06]. We therefore place three guards inside the update rules rather than in an appendix: (i) multiplier clipping, λ_c ∈ [0, λ_max]; (ii) confidence-gated updates — λ_c and q_c are updated only once the window holds at least n_min class-c episodes; (iii) quota smoothing through the mixing floor ε. Keeping failure exposure in the data stream also follows the position that reward-model alignment degrades when training over-represents success [S03]†.

**Hypotheses.** The hypotheses correspond one-to-one to the research problems of Section III.

**H1 (main).** In class-structured safe-driving environments, class-conditioned cost adaptation (λ_c, d_c) combined with the class-quota curriculum significantly reduces failure rates on rare, high-severity classes relative to uniform-penalty Lagrangian RL, without significant loss of overall success rate or return — because per-class channels restore the gradient pressure that aggregation erases (P1) and quotas supply the rare-class data that a static distribution lacks [S18][S30][S16].

**H2.** At equal total cost budget, taxonomy-induced multiple constraints ({d_c}, Σ_c d_c = d) achieve a better worst-class safety profile than a single aggregate constraint (d), because an aggregate constraint cannot detect violation redistribution across classes (P2).

**H3.** Unbounded per-class adaptation is unstable — rare-class estimation noise induces multiplier oscillation and performance collapse — and the bounded rules above mitigate this (P4).

Each hypothesis carries an explicit falsification condition, stated with the protocol in Section V. H2 and H3 are evaluated as controlled ablations within the H1 setup.

## V. Experimental Design

**Environment and scenarios.** All experiments run on the MetaDrive safe-driving suite (SafeMetaDriveEnv) [S30], which ships the standard Lagrangian baselines and a native cost channel, and whose official protocol separates training from test maps [S30]†. We instantiate class-structured scenario sets at two granularities: k = 5, mapping MetaDrive scenario compositions onto Bench2Drive's five ability groups [S31]†, and k = 8, following SafeBench's NHTSA-pre-crash-derived types [S32]†. Class frequencies are deliberately imbalanced so that two classes are rare by construction, mirroring the long-tail distribution that motivates P1; real-log long-tail scenarios can additionally be imported through ScenarioNet [S41].

**Metrics.** Primary: per-class failure rate ρ_c — the fraction of episodes run in class-c scenarios that end in failure. For H2: worst-class failure rate max_c ρ_c and per-class constraint violation rate (the fraction of evaluation batches with Ĵ_c > d_c). Secondary: episodic cost, success rate, and return as defined by the suite [S30], plus a CARLA-style type-weighted driving score using the Leaderboard coefficients [S20] as an aggregate consistency check. For H3: the oscillation amplitude of each λ_c (peak-to-trough range over a sliding training window) and the collapse frequency (the fraction of runs whose success rate falls below half of its running maximum without recovering).

**Baselines.** ① PPO-Lagrangian with the uniform single-channel cost — the standard configuration of the suite [S30]. ② Fixed severity weighting: the same k-channel structure with static weights transplanted from the CARLA coefficients [S20], no adaptation. ③ Difficulty-based curriculum in the style of CLIC [S13]: re-sampling by predicted failure probability, without class structure. ④ FT-CoCA ablations: cost adaptation only (no quota curriculum) and quota curriculum only (no cost adaptation).

**Protocol.** Five random seeds per configuration; per-class comparisons with Welch's t-test; train/test map separation per the official protocol [S30]. Budget allocation {d_c} ∈ {uniform, severity-proportional} is crossed with FT-CoCA and baseline ②. H2 compares single-budget against multi-budget constraint structure at equal total; H3 compares unbounded, clipping-only, and clipping-plus-confidence-gating adaptation rules within the H1 setup.

**Expected results and falsification conditions.** If H1 holds, FT-CoCA reduces the failure rates of the two rarest classes relative to ① while overall success stays within noise, and outperforms both single-half ablations in ④ — evidence that the closed loop, not either half, does the work. **H1 is rejected if**, over 5 seeds, the relative reduction in rare-class failure rate (the two lowest-frequency classes) versus ① is not statistically significant (p ≥ 0.05) or falls below 10%, or if success rate drops by 5 percentage points or more. If H2 holds, the {d_c} structure satisfies a "no critical-class violation" criterion more often than the single budget at equal total. **H2 is rejected if** the worst-class failure-rate improvement is not significant over 5 seeds (Welch's t-test, p ≥ 0.05). If H3 holds, removing the guards of Section IV yields visibly larger multiplier oscillation and more frequent collapse. **H3 is rejected if** unbounded and bounded adaptation do not differ significantly (p ≥ 0.05) in λ_c oscillation amplitude and collapse frequency — in which case the defenses are unnecessary and the method simplifies.

Negative outcomes are informative and will be reported: a negative H1 with positive single-half ablations indicates the two halves interfere; a negative H2 says aggregate constraints suffice and the taxonomy earns nothing; a negative H3 removes two hyperparameters.

## VI. Limitations & Safety Discussion

**Reward hacking of adaptive signals.** Any scheme that adapts its own cost signal invites the policy to game the adaptation — the central risk imported by P4. FT-CoCA keeps the attack surface deliberately small: the taxonomy, class budgets, and cost definitions are fixed; only the k multipliers and sampling quotas adapt, and only inside the guards of Section IV (multiplier clipping, confidence-gated updates, quota floor). H3 turns the necessity of these guards into an experimental question with an explicit rejection condition rather than a design assumption. Defenses against hacking of adaptive reward signals are actively studied in RLHF and verifiable-reward settings, notably gradient regularization [S06]; whether such defenses transfer to class-conditioned constraint adaptation is untested, and we read a negative H3 as evidence that our guards are redundant, not that the risk is absent.

**Scenario class as failure proxy.** As announced in Section III, a failure inherits the class of the scenario in which it occurs. This first approximation conflates scenario type with failure type: one merging scenario can end in a rear-end collision or an off-road excursion, so per-class statistics mix distinct failure mechanisms and bias both multipliers and quotas. Granularity compounds the issue — coarse k blurs attribution, fine k starves estimation — and our protocol probes only k = 5 and k = 8. Event-level failure classification would sharpen attribution but reintroduces the reliability problem below.

**No online semantic classification.** The natural extension — classifying failures online with a VLM — is excluded by design: semantic inference is inherently delayed relative to real-time control [S07]†, and driving-domain VLMs show documented reliability gaps, producing plausible but visually ungrounded judgments [S38]. Metadata-based scenario tagging keeps the loop fast and auditable; VLM classification remains an offline extension path.

**Evidence and scope.** Several load-bearing claims rest on a single primary source each (marked †), including the benchmark taxonomies that define our classes. All proposed validation is simulation-only, and our constructed class imbalance approximates rather than reproduces real long-tail distributions [S18]†. This paper specifies hypotheses and a protocol; it reports no experimental results.

## VII. Conclusion

RL training for autonomous driving collapses heterogeneous failures into one scalar cost, while the evaluation protocols that certify the same policies weight failure types explicitly. We formalized this mismatch in a CMDP whose cost is structured by a discrete failure taxonomy, and proposed FT-CoCA, which uses one per-class failure statistic to adapt per-class Lagrangian multipliers and scenario-sampling quotas in a single closed loop. Three falsifiable hypotheses — selective rare-class failure reduction (H1), a better worst-class profile at equal total budget (H2), and the necessity of bounded adaptation (H3) — are paired with a MetaDrive protocol [S30] and explicit rejection conditions. The design is deliberately minimal: no learned reward model, no VLM in the loop, an auditable cost structure. If the hypotheses survive, the failure taxonomies that benchmarks already ship become a training signal for safe driving RL, not an evaluation-only artifact.

## References

*(Source IDs [S##] map to `research/SOURCES.md`. Entries whose full bibliographic details are still unconfirmed there are marked ‡ and will be finalized before submission; titles are as registered, anchored by arXiv ID.)*

- [S01] X. Zheng et al., "CoIRL-AD: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving," ICML 2026 poster; arXiv:2510.12560.
- [S03] R. Tian, Y. Wu, A. Bajcsy, "Position: Good Embodied Reward Models Need Bad Behavior Data," ICML 2026 position track spotlight; arXiv:2606.01036.
- [S04] H. Li et al., "Failure-Aware RL: Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation," arXiv:2601.07821, 2026.
- [S06] J. Ackermann, M. Noukhovitch, T. Ishida, M. Sugiyama, "Gradient Regularization Mitigates Reward Hacking in RLHF and Verifiable Rewards," ICML 2026; arXiv:2602.18037.
- [S07] Z. Huang et al., "TIC-VLA: A Think-in-Control Vision-Language-Action Model for Robot Navigation in Dynamic Environments," ICML 2026 poster; arXiv:2602.02459.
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
- [S41] Q. Li et al., "ScenarioNet: Open-Source Platform for Large-Scale Traffic Scenario Simulation and Modeling," NeurIPS Datasets & Benchmarks, 2023.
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
| III. Problem Formulation | 456 | 500 | OK |
| IV. Proposed Hypothesis & Method | 597 | 800 | OK |
| V. Experimental Design | 523 | 700 | OK |
| VI. Limitations & Safety Discussion | 341 | 350 | OK |
| VII. Conclusion | 141 | 150 | OK |
| **합계 (전 섹션)** | **3,381** | **3,850** | **전 섹션 예산 내 — WRITE 완료** |

측정 방법: 섹션 본문 전체(인용 태그·각주 포함)를 공백 기준 분할, PowerShell `Measure-Object -Word` (2026-07-12).

## Revision Log

- (r1, F1) §IV H1: "overall success rate" → "overall success rate or return" — HYPOTHESES.md H1과
  정확 대응 (리뷰 판정 ACCEPT 후 카메라레디 권고 반영). F2~F6은 제출 전 잔여 권고로 유지.
