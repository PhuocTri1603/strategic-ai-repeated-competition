# When Experience Becomes a Liability: Strategic Learning and Technological Regime Shifts in Repeated Cournot Competition
Working manuscript — Phase 4, researcher review required. Title is provisional: liability means reduced relative value or benchmark suitability, not negative primary ERE.

## Abstract
We study how technological regime shifts change the economic value of accumulated strategic experience in repeated Cournot competition. A task-independent AI adoption decision changes marginal costs and the duration of production benefits. Within a strict prisoner's dilemma, changing benefit duration alters the feasibility of cooperative memory-one equilibria. Matched-history simulations compare retention and resetting of a focal Q-learning firm's value table across six opponent rules and four technology paths, with 2,750 independent seed blocks. Retention raises mean cumulative profit over the first 1,000 post-change rounds in all twelve primary cells. Relative to no-shock controls, however, upgrading reduces the value of experience against TFT and another learner, while downgrading reduces it against all six opponents. Retained policies remain almost unchanged after upgrading, including against WSLS whose optimal response changes. Profit advantage and measured recovery need not coincide. These findings distinguish private transition returns, shock-induced changes in experience value, and adaptation to a target-regime reference.

## 1. Introduction and positioning
Technological change alters both production returns and strategic incentives. Firms deploying learning-based pricing or quantity systems must decide whether accumulated policy knowledge remains useful when technology changes. Resetting eliminates old value estimates but also sacrifices learned information. Posen and Levinthal (2012), Chasing a Moving Target: Exploitation and Exploration in Dynamic Environments, provides a conceptual link to learning under changing environments; Calvano et al. (2020), Artificial Intelligence, Algorithmic Pricing, and Collusion, motivates strategic interaction among learning algorithms. Our contribution is not a claim that these papers omit all technological change, nor that simulated cooperation proves collusion. We isolate the economic value of retention versus reset under a payoff shift that preserves the stage-game class, then distinguish that value from its no-shock counterpart and from adaptation speed. Literature positioning and full bibliography require author review before submission.

Research question: How does technological change affect the value of accumulated strategic experience and firms' ability to adapt in repeated oligopolistic competition?

## 2. Model and analytical benchmarks
Let inverse demand be A-BQ, marginal cost c0-d*a_i, m=A-c0, binary adoption a_i, and per-decision fee F. Cournot quantity q_i=(m+2d*a_i-d*a_j)/(3B); payoff H*B*q_i^2-F*a_i. H denotes production cycles per decision, not persistent technology stock. Baseline m=8,B=1,d=1,F=10. Payoffs (T,R,P,S) at H3=(23.3333,21.3333,17,16.3333), H4=(34.4444,28.4444,26,21.7778). Both strict PD. At gamma=.95, WSLS cooperation condition gamma(R-P)>=T-R fails at H4 but holds at H3; Grim-like condition gamma(T-P)>=T-R holds in both. Threshold H values 3.365292 and 5.013928 respectively. P1 and P2 are analytical results, not empirical hypothesis tests. Exact DBR solves the stationary memory-one Bellman problem with zero terminal value for finite horizon regret. State order CC,CD,DC,DD. Against WSLS DBR switches CDDC to DDDD; against AllC and AllD DDDD is optimal in both regimes. Grim-like is memory-one, not unlimited-memory Grim Trigger. Distinguish opponent-specific DBR from mutual equilibrium. Cite frozen specification and Phase 1 proof/enumeration; no universal equilibrium upper bound.

## 3. Experimental design and identification
Q-learning alpha=.10,gamma=.95,epsilon=.05, uniform ties, zero initial Q. First round random with no update. Actual previous joint action is state. Pretrain 10000 rounds; permanent unannounced symmetric H shock at round 10001; post 10000. A0 3→3, A1 3→4, A2 4→3, A3 4→4. S1 retains focal Q; S3 resets focal Q only; identical prehistory and common random streams; opponent continues learning when applicable. S4 independently trained target reference, final 2000 evaluation rounds averaged across seeds. Six opponents AllC, AllD, TFT, WSLS, Grim-like, Q-learning. N=2750 seeds 2001–4750. Seed is replication unit. M1 mean absolute change in D probability across four states; M2 first third consecutive qualifying 200-round window within 5% of positive S4 mean, censor 10000; M3 discounted finite-horizon DBR regret for stationary opponents only; M4 ERE undiscounted paired cumulative profit. K=1000 primary, 100/5000/10000 exploratory. Paired t and 10000 bootstrap resamples; four separate Holm families 12/12/6/36. No-shock contrasts C_up=A1-A0, C_down=A2-A3, C_asym=C_up-C_down on ERE. These identify model-specific differences in retention advantage, not an empirical causal estimate for real firms. h=100 precision planning target, not minimum meaningful effect. WSLS A1 actual t half-width 100.2136, plug-in N2760, slightly misses target; no additional seeds.

## 4. Main results
### 4.1 Absolute value of experience
All twelve primary mean ERE estimates positive, Holm significant; range 42.0754 to 2718.2204. Reject negative mean ERE at K1000 in these cells, not negative transfer at all horizons or for every seed. Table 1 source: statistics.csv.gz and metrics.csv.gz, detailed prior ledger PHASE4_MAIN3B_ECONOMIC_RESULTS.md. Report t and bootstrap intervals, adjusted p, fee equivalents, ratio to mean S3. Numerical zero p-values are floating-point underflow, not literal zero probability.
### 4.2 Shock-adjusted experience value
Table 2 (mean [95% t CI]; Holm p; bootstrap CI):
| Opponent | C_up | C_down | C_asym |
|---|---|---|---|
| AllC | 1805.85 [1753.34,1858.35]; <.001; [1752.86,1859.43] | -2544.57 [-2597.19,-2491.96]; <.001; [-2598.27,-2491.10] | 4350.42 [4245.41,4455.42]; <.001; [4244.17,4457.95] |
| AllD | 1587.52 [1540.45,1634.60]; <.001; [1539.87,1635.95] | -1872.78 [-1919.27,-1826.29]; <.001; [-1920.55,-1826.07] | 3460.30 [3367.10,3553.50]; <.001; [3366.25,3555.53] |
| TFT | -587.48 [-614.47,-560.49]; <.001; [-613.81,-560.94] | -234.15 [-258.97,-209.33]; <.001; [-259.29,-209.77] | -353.33 [-401.08,-305.58]; <.001; [-399.68,-306.34] |
| WSLS | 287.01 [224.03,349.99]; <.001; [223.54,348.14] | -1884.21 [-1940.24,-1828.18]; <.001; [-1939.57,-1829.53] | 2171.22 [2061.18,2281.26]; <.001; [2062.06,2279.99] |
| Grim-like | 1585.02 [1537.94,1632.11]; <.001; [1538.00,1632.95] | -1873.67 [-1920.15,-1827.19]; <.001; [-1921.35,-1827.23] | 3458.70 [3365.52,3551.87]; <.001; [3365.36,3554.25] |
| Q-learning | -179.43 [-269.90,-88.95]; .0001032; [-269.61,-88.36] | -1008.97 [-1070.47,-947.47]; <.001; [-1068.89,-947.76] | 829.54 [710.05,949.04]; <.001; [711.78,948.42] |

All downgrades erode relative experience value; upgrades have heterogeneous signs. TFT negative asymmetry despite raw A1>A2. WSLS also history-dependent, so do not generalize negative C_up to all history-sensitive opponents. Different H scales complicate raw level comparison.
### 4.3 Profit versus adaptation
Q-learning A1 ERE425.89; RMST point estimates approximately 5123 vs5055, censoring 15.96% vs18.80% (S1/S3). Descriptive dissociation, not significant paired speed reversal; S4 profit proximity is not policy convergence. See prior ledger for full table.

## 5. Mechanism and discussion
### 5.1 Policy persistence and regret
Extracted from Main artifact 15871279631, metrics and diagnostics, K1000 means:
| Opponent | A1 M1 S1/S3 | A2 M1 S1/S3 | A1 stability S1/S3 | A2 stability S1/S3 | A1 TLR S1/S3 | A2 TLR S1/S3 | suitability loss A1/A2 |
|---|---|---|---|---|---|---|---|
| AllC | .0000/.2262 | .1701/.2283 | 1/.7619 | .8209/.7597 | 3.1038/53.0002 | 10.7745/17.6761 | 2.0276/-2 |
| AllD | .0003/.2266 | .1885/.2296 | .9997/.7615 | .8015/.7583 | 2.6437/37.3592 | 3.7669/5.8926 | 2.1841/-1.7778 |
| TFT | .0006/.4658 | .3405/.4624 | .9994/.4974 | .6415/.4995 | 2.4760/11.6799 | 22.8254/31.1859 | -8.9903/12.2122 |
| WSLS | .0010/.4607 | .3523/.4560 | .9989/.5041 | .6292/.5055 | 28.9073/55.5057 | 19.9368/33.6284 | 19.6402/2.7216 |
| Grim-like | .0003/.4040 | .1897/.4072 | .9996/.3878 | .8003/.3844 | 2.7103/37.3661 | 3.7681/5.8926 | 2.2691/-1.7778 |
| Q-learning | .0100/.4665 | .3437/.4740 | .9895/.4959 | .6382/.5005 | NA | NA | NA |

Suitability is change in discounted DBR gap for frozen old policy between regimes; positive means deterioration. Not defined against adaptive opponent. WSLS A1 strongest positive suitability loss, despite near-complete persistence and positive ERE; retaining suboptimal policy can outperform cold reset. TLR lower for S1 than S3 across stationary cells, but not zero. Greedy stability measures statewise argmax set preservation, not frequency of identical realized actions. M1 not distance to DBR. H1 supported descriptively in selected cells, not all. P3 consistent with WSLS evidence; H3 learning/exploration parameter effects untested at fixed baseline. H4 directional heterogeneity supported, not hysteresis.
### 5.2 Frozen policy decomposition
Means at K1000, direct shared by branches; adaptation is endpoint frozen policy pair value minus old pair value in target regime. Total is sum, not realized ERE.
| Opponent | A1 direct | A1 adaptation S1/S3 | A2 direct | A2 adaptation S1/S3 |
|---|---:|---:|---:|---:|
| AllC | 11009.7293 | 0/-2700.7992 | -11011.1111 | -674.7199/-909.1515 |
| AllD | 8890.8435 | -.7304/-1880.8973 | -8911.1111 | -249.3423/-304.8653 |
| TFT | 7545.3893 | .8369/-702.4579 | -7700.7918 | -549.5760/-1004.7370 |
| WSLS | 8015.1691 | 1.5496/-1801.0122 | -9133.0072 | -360.1441/-992.4890 |
| Grim-like | 8886.5455 | 1.4571/-1875.7927 | -8911.1111 | -250.8884/-304.8653 |
| Q-learning | 8095.4736 | -37.0018/-512.0813 | -8595.3208 | 973.9960/654.2333 |

Endpoint frozen pair changes include opponent response; cannot isolate a causal memory mechanism or reconstruct realized profit difference. A1 S1 changes are small relative to direct effects. A2 policy changes are larger; Q-learning positive adaptation partially offsets negative direct shock. Management implication: evaluate retention against reset and target-policy benchmarks separately; monitor transition profits and recovery independently. Do not recommend a specific untested hybrid reset strategy.
## 6. Conclusion and limitations
Experience is a private transition asset relative to cold reset in all primary mean comparisons, but its relative value can erode under technological change and policy persistence can be costly relative to DBR. Fixed parameters, stylized duopoly, no external validation, no direct paired RMST contrast test, no H3 parameter variation. No additional simulation authorized. Future work is not evidence.
## Data and code availability
Release main3b-v1.0.0; run 47358306793; source ff797ab891fa9fcc6800d7a50ec6226a643d1d0f; artifact 15871279631. Phase 3 closure and evidence ledger in docs. Planned figures: primary ERE with CIs; no-shock contrasts; M1 and stability; RMST and censoring; WSLS benchmark mechanism. Generate only from archived tables. References and final figures pending author review.
