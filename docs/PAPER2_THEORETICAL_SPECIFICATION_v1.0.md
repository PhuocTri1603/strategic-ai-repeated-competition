# When Experience Becomes a Liability: Strategic Learning and Technological Regime Shifts in Repeated Cournot Competition

**Specification v1.0 — 2026-12-04 | D1–D7 approved; validation gates open**

Research question: How does technological change affect the value of accumulated strategic experience and firms' ability to adapt in repeated oligopolistic competition?

This document freezes the approved design, not empirical findings. No simulation engine is authorized in Phase 0. Changes require researcher approval. Paper 2 is separate from Paper 1.

## D1–D2. Economic environment

Two symmetric firms simultaneously choose adoption $a_i\in\{0,1\}$ (C=0, D=1), then produce at the interior Cournot equilibrium. Demand is $p=\max(0,A-B(q_1+q_2))$, marginal cost $c_i=c_0-da_i$, and $m=A-c_0>d>0$, $B>0$, $F>0$. Baseline A has H production cycles per decision round, no residual technology across rounds, and one upfront adoption fee. Thus

$$q_i^*=(m+2da_i-da_j)/(3B),\qquad \pi_i=HB(q_i^*)^2-Fa_i.$$

Extension B (deferred): remaining technology duration $\tau_i\in\{0,\ldots,H-1\}$; adoption renews duration, otherwise duration declines by one to zero. Effective cost reduction applies if adoption occurs or remaining duration is positive. Extension requires its own state and validation; not part of baseline.

| Outcome | Focal payoff |
|---|---|
| CC | $R=Hm^2/(9B)$ |
| DC | $T=H(m+2d)^2/(9B)-F$ |
| CD | $S=H(m-d)^2/(9B)$ |
| DD | $P=H(m+d)^2/(9B)-F$ |

$T-R=4Hd(m+d)/(9B)-F$; $R-P=F-Hd(2m+d)/(9B)$; $P-S=4Hmd/(9B)-F$.

Define $F_1=Hd(2m+d)/(9B)$, $F_2=4Hmd/(9B)$, $F_3=4Hd(m+d)/(9B)$. Since m>d, these are strictly ordered. Deadlock: F<F1; strict PD: F1<F<F2; Snowdrift: F2<F<F3; cooperation dominant: F>F3. Boundaries are separate weak-incentive cases. Experiment A stays within strict PD; Experiment B crosses regimes and is deferred.

## D3. Information architecture

Production is a reduced-form stage equilibrium after adoption; the strategic agent does not receive the payoff mapping or opponent decision rule. Information consists of public past actions and own realized rewards. Q-learning compresses this history to own and opponent previous actions, four states and eight Q-values. This is a bounded-rational memory-one representation, not a claim of Markov sufficiency against arbitrary opponents. Controlled comparisons use stationary memory-one opponents; generalized Axelrod comparisons are deferred and require eligibility audit. Extension B requires residual technology states and a separately validated information specification.

S1 is an unannounced shock, retaining the Q-table. The strategic layer observes realized reward, not the changed parameter. Latency of H is a modeling restriction at the decision layer, not a claim that real firms cannot observe elapsed time. Public fee disclosure (S2) requires a specified algorithmic response; disclosure alone does not change a Q learner with unchanged inputs.

## D4. Decision mechanisms

B1: fixed behavioral rules; B2: heuristics with internal belief/history updates; L: tabular value-based learning; E: equilibrium/optimization benchmarks. B2 is not necessarily nonlearning. All eligible rules require consistent action and payoff mapping.

Q starts at zero. Round 1 is uniform random 50–50, with no artificial state and no Q update. From round 2, use the actual previous joint action. Reward is raw economic profit. Update only the visited state-action entry:

$$Q_i(s,a)\leftarrow Q_i(s,a)+\alpha[\pi_i+\gamma\max_{a'}Q_i(s',a')-Q_i(s,a)].$$

Epsilon-greedy: probability 1-epsilon chooses a greedy action; epsilon chooses uniformly among both actions. Uniform tie-breaking among greedy actions is approved: when both tie, each has probability 0.5. Use a dedicated reproducible random stream indexed by seed, round, player and purpose. Baseline alpha=.10, gamma=.95, epsilon=.05, homogeneous and constant. Value persistence and exploration scarcity are distinct mechanisms. No guaranteed convergence against adaptive opponents.

Baseline discounting is per decision round. Robustness R6 uses cycle discount beta, round discount beta^H, and reward $r^{PV}=\beta(1-\beta^H)B(q_i^*)^2/(1-\beta)-Fa_i$ (fee at start, production cash flows at cycle ends). Recompute payoff regimes and equilibrium thresholds under this convention. Beta calibration remains open.

## D5. Optimization benchmarks

SGNE: mutual D in strict PD, with payoff P and infinite-horizon value P/(1-gamma). This is also a repeated-game equilibrium, not necessarily myopic behavior.

Exact DBR applies to a known stationary memory-one opponent. For a consistent global state ordering, solve $V_i(s)=\max_{a_i}\sum_{a_j}\sigma_j(a_j|s)[\pi_i(a_i,a_j)+\gamma V_i(s')]$. The operator is a contraction for gamma<1. Finite-horizon regret uses backward induction with zero terminal value. Longer-memory and learning opponents do not automatically admit this four-state MDP.

Memory-one equilibrium requires mutual optimality at every public state. For pure policy pairs evaluate $V_i=(I-\gamma M)^{-1}u_i$ and check every unilateral one-shot deviation. Enumerate 16 policies per player, 256 ordered pairs. This does not enumerate mixed or longer-memory equilibria. Use memory-one subgame-perfect equilibrium terminology; the state is public strategic history, not a physical technology stock. Equilibrium is not a universal profit upper bound.

State order CC, CD, DC, DD. AllD=(D,D,D,D); WSLS=(C,D,D,C); Grim-like=(C,D,D,D). Grim-like is not original unlimited-memory Grim Trigger. WSLS continuation values at CC/DD are R/(1-gamma), at CD/DC are P+gamma R/(1-gamma). Cooperation incentive is gamma(R-P)>=T-R; punishment incentive P-S+gamma(R-P)>=0 holds in strict PD. Grim-like values are R/(1-gamma) at CC and P/(1-gamma) otherwise. Its cooperation incentive is gamma(T-P)>=T-R; punishment is optimal in strict PD.

$$\gamma^*_{WSLS}=\frac{T-R}{R-P}=\frac{4Hd(m+d)-9BF}{9BF-Hd(2m+d)}$$
$$\gamma^*_{Grim}=\frac{T-R}{T-P}=\frac{4Hd(m+d)-9BF}{Hd(2m+3d)}.$$

Learning regret is DBR value minus learner value under identical opponent, initial state, horizon and discount. Restraint index RI=(mean per-firm industry profit-P)/(R-P), evaluated within a regime. RI is not bounded to [0,1] in general and does not establish tacit collusion.

## D6. Regime shift and identification

Technology vector theta=(F,d,H); m,B,gamma fixed. Exogenous, permanent, symmetric, unanticipated single-parameter change at t*. Preserve history and Q immediately before first post-shock update. Baseline m=8,B=1,d=1,F=10.

| Scenario | Pre H | Post H |
|---|---:|---:|
| A0 | 3 | 3 |
| A1 | 3 | 4 |
| A2 | 4 | 3 |
| A3 | 4 | 4 |

Within strict PD, $H^*_{WSLS}=9BF(1+\gamma)/(d[4(m+d)+\gamma(2m+d)])$; $H^*_{Grim}=9BF/(d[4(m+d)-\gamma(2m+3d)])$. Feasibility holds below or at each threshold (positive denominators in baseline). Strict PD H bounds: 9BF/(4md)<H<9BF/[d(2m+d)]. Baseline thresholds 3.365292 and 5.013928; PD interval (2.812500, 5.294118). Integer H=1,2 cooperation dominant; 3,4,5 PD; 6 deadlock. Snowdrift interval (2.5,2.8125) has no integer H. Cross-regime experiments deferred.

S1 retain focal Q; S3 reset focal Q to zero; both branch from identical prehistory, opponent state and current state, with common random streams. Opponent continues normally, including learning if applicable. S4 independently trained in target regime with equal training budget is a reference, not proof of full adaptation. S2 disclosure deferred. Include reset branches in no-shock controls.

M1 policy distance: mean across four states of absolute difference in D probability relative to pre-shock policy. M2 adaptation lag: time to sustained proximity to S4 reference profit; censor if not achieved. M3 transitional learning regret TLR(K)=finite-horizon DBR value minus expected discounted K-round learner profit, only for stationary memory-one opponents. M4 ERE(K)=expected undiscounted sum of S1 minus S3 focal profits over K post-shock rounds. Positive/negative ERE indicates benefit/cost of retention relative to reset, not proof of a psychological competency trap.

Frozen-policy decomposition with common initial state and evaluation convention: direct effect = V(old,theta2)-V(old,theta1); adaptation effect = V(new,theta2)-V(old,theta2); sum = total difference. For this decomposition old/new denote frozen policy pairs; adaptation includes opponent responses, not a separately identified memory effect.

## D7. Experimental protocol and inference

10,000 pre-shock rounds; t*=10,001; 10,000 post-shock rounds; total 20,000. Do not assume convergence. Report state-action counts, greedy policy stability, rolling profit; retain unstable seeds. Baseline opponents AllC, AllD, TFT, WSLS, Grim-like, Q-learning. Initial actions of fixed opponents and exact library variants must be documented before implementation.

Four scenarios x six opponents x two intervention branches. Reuse prehistory by origin regime. In QL-vs-QL reset only focal learner. Independent seed blocks are replication units, not rounds or individual firms. Common random numbers indexed by seed, round, player and purpose; preserve opponent state at branching. Technical validation 10 seeds, pilot 100, main provisionally 1,000 independent seeds. Pilot determines main N by precision, not significance. At N=1000, 24,000 matched pairs and 600 million interaction rounds with reused prehistory, excluding S4 and robustness.

Evaluation horizons K=100,1000,5000,10000; primary ERE K=1000. M2 uses 200-round windows, tolerance 5% of absolute positive S4 reference profit, three consecutive nonoverlapping qualifying windows; right-censor at 10,000. S4 reference profit is estimated from independently trained target-regime learners with equal training budget. Store P, R and DBR separately as theoretical references, not pooled with S4. Exact averaging window and event timestamp remain open before main experiment. Report censoring and Kaplan–Meier estimates. Secondary outcomes M1–M3, cumulative profit, profit per production cycle (total profit divided by total cycles), adoption rate and RI. No composite score.

For each seed compute paired difference D_r=sum(S1 profit-S3 profit). Estimate mean and SE=s_D/sqrt(N), 95% t interval, paired t-test, paired bootstrap 10,000 resamples. Report absolute economic effect. Shock-induced contrasts: ERE(A1)-ERE(A0), ERE(A2)-ERE(A3), computed within shared seed blocks. Holm correction for prespecified primary family; apply Holm–Bonferroni separately within each prespecified primary hypothesis family (e.g. ERE across primary scenarios and opponents); exploratory analyses are separate. Exact membership and economic precision h remain open before main run. Approximate N=(1.96 s_D/h)^2 rounded up. Preserve dependence when resampling across scenarios. Wilcoxon not default because estimand differs. S4 uncertainty must be accounted for or explicitly condition on a fixed independent reference.

Robustness one factor at a time: R1 alpha=.01,.05,.20; R2 epsilon=.01,.10,.20; R3 gamma=.80,.90,.99; R4 alternative Q initialization; R5 pretraining 5,000/20,000 rounds; R6 cycle discounting. No full factorial grid. Alternative initialization, beta and robustness seed budget require operational specification. Experiment B, full Axelrod and persistent technology extension deferred.

## Propositions and hypotheses

P1: Technology can change cooperative equilibrium feasibility within strict PD (proved for WSLS). P2: punishment mechanisms have distinct feasibility thresholds (WSLS vs Grim-like). P3: adaptive agents may retain formerly suitable policies after a shock (hypothesis, not theorem).

H1: technology changes may reduce suitability of previously learned policies within the same game class. H2: retained experience may cause negative transfer. H3: learning and exploration rates affect adaptation lag and transition loss; direction not assumed. H4: adaptation may be asymmetric across shock directions; asymmetry alone does not establish hysteresis.

## Mathematical consistency audit

| Quantity | H=3 | H=4 |
|---|---:|---:|
| T | 23.333333 | 34.444444 |
| R | 21.333333 | 28.444444 |
| P | 17.000000 | 26.000000 |
| S | 16.333333 | 21.777778 |
| T-R | 2 | 6 |
| R-P | 4.333333 | 2.444444 |
| P-S | .666667 | 4.222222 |
| WSLS threshold | .461538 | 2.454545 |
| Grim-like threshold | .315789 | .710526 |

User-supplied enumeration reports 3 pure pairs at H=3 (AllD, WSLS, Grim-like symmetric pairs), 2 at H=4 (AllD, Grim-like). Independent verification pending. User-supplied symbolic script failed at final f-string syntax; formulas above are algebraically derived. Paper 1 reported H=4 P=25.444 and S=21.222 in prior discussion; exact manuscript/engine not inspected, discrepancy unresolved. Do not claim numerical compatibility. D1–D7 approved, but validation is not complete.

## Roadmap and gates

Phase 0: freeze specification, reconcile Paper 1, review novelty and archive decisions. Phase 1: independently verify payoff algebra, enumerate 256 pairs, validate DBR. Phase 2: minimal engine and 10-seed technical validation only after Phase 1 passes. Phase 3: pilot, lock precision and main sample, run A. Phase 4: interpret H1–H4, targeted robustness, manuscript. No simulation engine in Phase 0.

## Appendix: decision register and open checks

D1–D7 approved by researcher; operational sample size provisional. Baseline parameters are listed in D2/D4/D6/D7; extensions not authorized for immediate execution. Open checks: exact Paper 1 source reconciliation; independent enumeration and DBR; Axelrod eligibility/version; literature novelty; fixed opponent initial actions; S4 reference and adaptation event convention; primary testing family and precision threshold; robustness calibration. Record amendments explicitly rather than silently changing frozen decisions.