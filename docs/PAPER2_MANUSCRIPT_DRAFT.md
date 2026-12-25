# Valuable Inertia: Strategic Learning and Technological Regime Shifts in Repeated Cournot Competition
**Phuoc Tri Vo** — Independent Researcher, Vietnam (tri.vp@vnp.edu.vn)

**Bich Thu Luu** — University of Economics and Law, Ho Chi Minh City, Vietnam; Vietnam National University, Ho Chi Minh City, Vietnam (thulb@uel.edu.vn)

Corresponding author: Bich Thu Luu (thulb@uel.edu.vn).

Working paper — preprint; final submission approval pending.

## Abstract
When a technological regime shift alters payoffs in an oligopoly, firms using reinforcement learning face a practical dilemma: retaining prior value estimates preserves accumulated knowledge but risks anchoring choices in an outdated regime, whereas resetting eliminates legacy estimates at the cost of relearning from scratch. Using matched-history simulations across 2,750 independent seed blocks, six opponent rules, and four technology paths in a repeated Cournot setting with binary AI adoption, we find that retaining experience yields higher mean cumulative profit over the first 1,000 post-shock rounds than resetting across all twelve primary regime-shift cells. Yet benchmark and no-shock comparisons qualify this advantage. Against win-stay, lose-shift (WSLS) under a regime upgrade, the cooperative memory-one equilibrium becomes infeasible and the dynamic best response changes, yet retained experience outperforms resetting by 1,829.23 profit units despite near-unchanged greedy policies. Relative to no-shock baselines, downgrades reduce the retention advantage across all six opponents, while upgrades reduce it against tit-for-tat (TFT) and another Q-learning firm in raw payoff units. Normalization by a common regime-specific payoff benchmark additionally reverses the positive WSLS upgrade contrast. Higher transition profit need not imply faster recovery to the target-regime reference. Strategic experience can therefore remain a valuable transition buffer even when the policies it preserves are no longer optimal.

## 1. Introduction
Firms using reinforcement learning to set prices or quantities may encounter technological shifts that change both production returns and the strategic incentives governing rival responses. Accumulated value estimates are not merely a neutral summary of the past: keeping them may protect short-run returns from cold-start exploration losses, while also slowing adjustment when competitive incentives change. Resetting removes legacy estimates but sacrifices information acquired through prior interaction. Whether that sacrifice is economically justified depends on the transition path, not solely on the optimal policy in the destination regime.

This paper connects research on organizational adaptation and routines in changing environments (Posen and Levinthal, 2012; March, 1991; Levinthal and March, 1993) with research on strategic interaction among learning algorithms in repeated oligopoly (Calvano et al., 2020). We ask how technological change affects the value of accumulated strategic experience and firms' ability to adapt in repeated oligopolistic competition. Our central contribution is to show that strategic experience can remain economically valuable during a regime transition even when the policies it preserves are no longer optimal. Strategic interdependence may qualify that advantage, as the retention premium varies across rival rules and relative to no-shock paths.

We separate three questions. First, does retaining experience beat resetting in cumulative transition profit? Second, how does a regime shift change that advantage relative to continued learning without a shock, including after adjustment for payoff scale? Third, does the profit advantage coincide with recovery to a target-regime reference? These comparisons distinguish the value of accumulated information from the optimality of the policy it supports. We do not claim that prior work ignores technological change, nor interpret simulated profits as evidence of collusion.

The WSLS upgrade provides a particularly informative case because the analytical benchmark changes while the retained policy remains nearly unchanged. The matched-history design makes it possible to compare this persistence with the alternative of discarding the same learned estimates. The resulting evidence motivates a transition-oriented evaluation of learning systems rather than a presumption that either retention or resetting is universally desirable.

## 2. Related Literature
Repeated-game theory establishes the role of future returns and punishment in sustaining cooperation (Friedman, 1971; Abreu, 1988). Memory-one strategies provide tractable behavioral mechanisms: Nowak and Sigmund (1993) study WSLS, Nowak et al. (1995) finite automata and noise, and Posch (1999) WSLS under changing games. We specialize these foundations to technology-dependent Cournot payoffs rather than claim new general equilibrium theory.

Organizational learning connects accumulated experience to routines (Levitt and March, 1988), the exploration–exploitation tradeoff (March, 1991), and learning myopia (Levinthal and March, 1993). Posen and Levinthal (2012) show that environmental change alters returns to both accumulated knowledge and search. Their moving-target framework motivates our distinction between policy suitability and the transition cost of abandoning experience. Tsang and Zahra (2008) provide the organizational unlearning perspective; resetting a Q-table is a narrow computational intervention, not a complete organizational analogue.

Watkins and Dayan (1992) establish Q-learning under convergence conditions not guaranteed here with constant learning rates and adaptive opponents. Taylor and Stone (2009) survey transfer across reinforcement-learning tasks. Calvano et al. (2020) demonstrate learned pricing and punishment in repeated oligopoly. Our adoption game differs in its explicit permanent payoff shock and matched retention/reset comparison. The contribution bridges Posen and Levinthal's changing environment with Calvano et al.'s strategic interdependence, distinguishing transition profits, benchmark regret and recovery. We do not claim priority over all nonstationary learning research or infer collusion from profits.

## 3. Theoretical Model and Analytical Benchmarks
Consider a repeated Cournot duopoly in which inverse demand is $A-BQ$ and firm $i$ chooses a binary AI adoption action $a_i$. Adoption reduces marginal cost to $c_0-da_i$ and entails a fee $F$ per decision. Writing $m=A-c_0$, the Cournot quantity and decision-period payoff are

$$q_i=\frac{m+2da_i-da_j}{3B},\qquad \pi_i=HBq_i^2-Fa_i.$$

The parameter $H$ represents production cycles per decision rather than a persistent technology stock. The baseline fixes $m=8$, $B=1$, $d=1$, and $F=10$, with $H\in\{3,4\}$. The resulting payoffs $(T,R,P,S)$ are $(23.3333,21.3333,17,16.3333)$ at $H=3$ and $(34.4444,28.4444,26,21.7778)$ at $H=4$. Both environments satisfy the strict prisoner's dilemma ordering.

The preservation of the stage-game class does not imply preservation of repeated-game incentives. At $\gamma=.95$, the WSLS cooperation condition $\gamma(R-P)\geq T-R$ holds in the lower regime but fails in the higher regime. In contrast, the Grim-like condition $\gamma(T-P)\geq T-R$ holds in both. The corresponding threshold values of $H$ are 3.365292 and 5.013928, respectively. These analytical results constitute P1 and P2 rather than empirical hypothesis tests.

To distinguish mutual equilibrium from individual optimality, we compute an exact dynamic best response (DBR) against stationary memory-one opponents. The finite-horizon regret benchmark uses zero terminal value. In state order CC, CD, DC, DD, the best response against WSLS changes from CDDC to DDDD, whereas DDDD remains optimal against AllC and AllD. Grim-like denotes a memory-one rule, not an unlimited-memory Grim Trigger. Table 1 summarizes the locked analytical benchmarks; the derivations and enumeration are documented in the Phase 1 specification. DBR is an opponent-specific benchmark, not a universal equilibrium upper bound.

### 3.1 Stage-game incentives and equilibrium feasibility

The interior quantity follows from the first-order condition $A-c_i-2Bq_i-Bq_j=0$ and its counterpart for the rival. Substitution gives the four adoption payoffs

$R=Hm^2/(9B),\quad T=H(m+2d)^2/(9B)-F,$
$S=H(m-d)^2/(9B),\quad P=H(m+d)^2/(9B)-F.$

For $m>d>0$, $B>0$, and $F>0$, strict PD requires $T>R>P>S$. Define $F_1=Hd(2m+d)/(9B)$, $F_2=4Hmd/(9B)$ and $F_3=4Hd(m+d)/(9B)$. Since $F_1<F_2<F_3$, the ordering is equivalent to $F_1<F<F_2$: the differences are $T-R=F_3-F$, $R-P=F-F_1$, and $P-S=F_2-F$. Equivalently, $9BF/(4md)<H<9BF/[d(2m+d)]$. Both experimental regimes lie within this interval. Mutual defection is the stage-game equilibrium.

**Proposition 1.** A change in technology can eliminate a cooperative memory-one equilibrium without changing the strict PD ordering. Under symmetric WSLS, cooperation states CC and DD have continuation value $R/(1-\gamma)$; mismatch states have value $P+\gamma R/(1-\gamma)$. Comparing cooperation with a one-shot deviation yields $\gamma(R-P)\ge T-R$. Punishment is optimal because $P-S+\gamma(R-P)>0$. Thus the threshold is

$\gamma^*_{WSLS}=\frac{4Hd(m+d)-9BF}{9BF-Hd(2m+d)},\qquad H^*_{WSLS}=\frac{9BF(1+\gamma)}{d[4(m+d)+\gamma(2m+d)]}.$

**Proposition 2.** Punishment mechanisms differ in their technology thresholds. Under Grim-like, CC has value $R/(1-\gamma)$ and other states have value $P/(1-\gamma)$. A deviation at CC yields $T+\gamma P/(1-\gamma)$, giving $\gamma(T-P)\ge T-R$; punishment elsewhere is optimal in strict PD. Hence

$\gamma^*_{Grim}=\frac{4Hd(m+d)-9BF}{Hd(2m+3d)},\qquad H^*_{Grim}=\frac{9BF}{d[4(m+d)-\gamma(2m+3d)]}.$

With positive denominators in the baseline, feasibility holds at or below the respective H thresholds. These conditions concern the specified pure memory-one profiles, not all repeated-game equilibria. Table 1 reports the resulting thresholds and best responses.

### 3.2 Dynamic best response

For a known stationary opponent with action probabilities $\sigma_j(b|s)$, the Bellman equation is

$V_i(s)=\max_a\sum_b\sigma_j(b|s)[\pi_i(a,b)+\gamma V_i((a,b))].$

The operator is a contraction in the sup norm for $\gamma<1$, since maximization and averaging cannot amplify the continuation difference beyond $\gamma$. For finite horizons replace the continuation by $V_{k-1}$ and set $V_0=0$. Pure stationary pairs can be evaluated using $V=(I-\gamma M)^{-1}u$ and checked against unilateral deviations at every state. The four-state representation is not assumed sufficient against a learning rival. P3 is a behavioral conjecture, not an analytical theorem: previously suitable policies may persist after a shock.

**Table 1. Analytical benchmarks and stationary infinite-horizon DBR**

| Quantity | H=3 | H=4 |
|---|---:|---:|
| T | 23.3333 | 34.4444 |
| R | 21.3333 | 28.4444 |
| P | 17.0000 | 26.0000 |
| S | 16.3333 | 21.7778 |
| WSLS discount threshold | 0.4615 | 2.4545 |
| Grim-like discount threshold | 0.3158 | 0.7105 |
| DBR AllC | DDDD | DDDD |
| DBR AllD | DDDD | DDDD |
| DBR TFT | CCCC | CCCC |
| DBR WSLS | CDDC | DDDD |
| DBR Grim-like | CDDD | CDDD |
| DBR Q-learning | Not applicable | Not applicable |

## 4. Hypotheses Development

The analytical benchmarks establish that technological change can alter the opportunity cost of a policy without altering the action set. The fixed adoption fee does not rise with the number of production cycles, so increasing H changes the relative return to unilateral adoption and the cost of sustaining cooperation. WSLS and Grim-like impose different continuation consequences following deviations, which explains why their feasibility thresholds differ. The analytical change in incentives need not be immediately reflected in learned values. Learning agents, however, do not observe the new payoff mapping directly. Their accumulated values summarize prior experience, and their updating process may preserve choices that were suitable in the origin regime. This motivates the original Phase 1 hypotheses, stated here before the results without redefining them in light of Main 3B.

**H1 (policy suitability).** Technology changes may reduce the suitability of previously learned policies within the same game class. The mechanism is a shift in continuation incentives; frozen-policy DBR gaps provide a diagnostic where a stationary benchmark exists.

**H2 (negative transfer).** Retained experience may cause negative transfer. Old values can favor actions with lower target-regime returns, potentially producing negative mean ERE relative to reset. The competing mechanism is the cost of rebuilding information from zero. The primary comparison adjudicates the sign at the prespecified horizon, not every possible environment.

**H3 (learning parameters).** Learning and exploration rates affect adaptation lag and transition loss, without an assumed direction. Updating and exploration can facilitate adjustment but also disrupt profitable exploitation. The fixed-parameter baseline cannot separately test this hypothesis.

**H4 (directional asymmetry).** Adaptation may differ across shock directions because origin policies and target incentives differ. No-shock-adjusted directional contrasts and recovery measures address different aspects of this prediction; asymmetry alone does not establish hysteresis.

## 5. Computational Experimental Design and Identification
The focal firm observes public past actions and its own realized reward, not the opponent rule or payoff mapping. Its four-state representation contains eight action values. The update for the visited entry is

$Q_i(s,a)\leftarrow Q_i(s,a)+\alpha[\pi_i+\gamma\max_{a'}Q_i(s',a')-Q_i(s,a)].$

The focal firm uses Q-learning with learning rate $\alpha=.10$, discount factor $\gamma=.95$, and exploration probability $\varepsilon=.05$. Ties are resolved uniformly, and initial Q-values are zero. The first action is random and does not trigger an update. Subsequent decisions use the actual previous joint action as the state.

Each trajectory begins with 10000 training rounds. At round 10001, an unannounced permanent symmetric change in $H$ is introduced, followed by 10000 post-change rounds. The design includes four technology paths: A0 (3→3), A1 (3→4), A2 (4→3), and A3 (4→4). The matched-history intervention compares S1, which retains the focal Q-table, with S3, which resets only that table. Both branches inherit identical prehistory and common random streams; an adaptive opponent continues learning. The intervention therefore identifies the total within-model effect of retaining rather than resetting the focal value table, including downstream rival responses. It does not separately identify the contribution of exploration, policy persistence, or opponent adaptation. The no-shock paths provide origin-regime controls for the ordinary cost of resetting even when the payoff mapping remains unchanged. S4 is an independently trained target-regime reference, constructed from the final 2000 evaluation rounds and averaged across seeds.

The opponent set comprises AllC, AllD, TFT, WSLS, Grim-like, and Q-learning. The main sample contains $N=2750$ seeds (2001–4750), with the seed serving as the replication unit. The primary estimand, M4 or $ERE(1000)$, is the paired difference in undiscounted cumulative focal profit between S1 and S3. The primary horizon is $K=1000$; horizons 100, 5000, and 10000 are exploratory.

Three complementary measures distinguish policy persistence from performance. M1 measures the mean absolute change in defection probability across four states. M2 records the end of the third consecutive qualifying nonoverlapping 200-round window within 5% of the positive S4 mean, with right-censoring at 10000 rounds. M3 measures discounted finite-horizon DBR regret for stationary opponents only. Thus recovery to the S4 profit reference is not equivalent to convergence of the underlying policy.

Inference uses paired t intervals and 10000 bootstrap resamples, with four separate Holm families of sizes 12/12/6/36. To separate the shock-related change in retention value from ordinary reset costs, we define $C_{\text{up}}=ERE_{A1}-ERE_{A0}$, $C_{\text{down}}=ERE_{A2}-ERE_{A3}$, and $C_{\text{asym}}=C_{\text{up}}-C_{\text{down}}$. These are model-specific contrasts, not empirical causal estimates for real firms. The precision planning target $h=100$ is not a minimum meaningful effect. The realized WSLS A1 t-interval half-width is 100.2136, with plug-in N2760; this small shortfall is retained without additional seeds.

## 6. Main Empirical Results
### 6.1 Absolute value of experience
Table 2 and Figure 1 establish the first empirical result: retaining experience yields positive mean ERE in all twelve primary cells, with estimates ranging from 42.0754 to 2718.2204. All twelve Holm-adjusted p-values are below .05, and both t and bootstrap intervals exclude zero. The evidence therefore rejects negative mean ERE at K1000 in these cells, but does not rule out negative transfer at other horizons or for individual seeds. The fee-normalized and profit-relative magnitudes in Table 2 provide complementary economic scales for interpreting the transition advantage.

**Table 2. Primary ERE(1000) and relative economic magnitude**

| Opponent | A1: H3→H4 ERE [95% t-CI] | A2: H4→H3 ERE [95% t-CI] | A1 as F multiples | A2 as F multiples | A1 / mean S3 profit | A2 / mean S3 profit |
|---|---:|---:|---:|---:|---:|---:|
| AllC | 2718.22 [2639.92,2796.52] | 175.74 [149.47,202.02] | 271.82 | 17.57 | 8.61% | 0.79% |
| AllD | 1891.53 [1835.92,1947.13] | 42.97 [34.23,51.72] | 189.15 | 4.30 | 7.89% | 0.26% |
| TFT | 707.01 [676.01,738.00] | 408.01 [356.99,459.03] | 70.70 | 40.80 | 2.57% | 2.10% |
| WSLS | 1829.23 [1729.01,1929.44] | 539.51 [482.71,596.30] | 182.92 | 53.95 | 6.77% | 2.78% |
| Grim-like | 1888.91 [1833.31,1944.52] | 42.08 [33.32,50.83] | 188.89 | 4.21 | 7.88% | 0.25% |
| Q-learning | 425.89 [330.81,520.97] | 280.40 [249.98,310.82] | 42.59 | 28.04 | 1.57% | 1.48% |

Numerical zero p-values are floating-point underflow, not literal zero probability.
### 6.2 Shock-adjusted experience value
**Table 3. No-shock-adjusted contrasts** (mean [95% t CI]; Holm p; bootstrap CI):
| Opponent | C_up | C_down | C_asym |
|---|---|---|---|
| AllC | 1805.85 [1753.34,1858.35]; <.001; [1752.86,1859.43] | -2544.57 [-2597.19,-2491.96]; <.001; [-2598.27,-2491.10] | 4350.42 [4245.41,4455.42]; <.001; [4244.17,4457.95] |
| AllD | 1587.52 [1540.45,1634.60]; <.001; [1539.87,1635.95] | -1872.78 [-1919.27,-1826.29]; <.001; [-1920.55,-1826.07] | 3460.30 [3367.10,3553.50]; <.001; [3366.25,3555.53] |
| TFT | -587.48 [-614.47,-560.49]; <.001; [-613.81,-560.94] | -234.15 [-258.97,-209.33]; <.001; [-259.29,-209.77] | -353.33 [-401.08,-305.58]; <.001; [-399.68,-306.34] |
| WSLS | 287.01 [224.03,349.99]; <.001; [223.54,348.14] | -1884.21 [-1940.24,-1828.18]; <.001; [-1939.57,-1829.53] | 2171.22 [2061.18,2281.26]; <.001; [2062.06,2279.99] |
| Grim-like | 1585.02 [1537.94,1632.11]; <.001; [1538.00,1632.95] | -1873.67 [-1920.15,-1827.19]; <.001; [-1921.35,-1827.23] | 3458.70 [3365.52,3551.87]; <.001; [3365.36,3554.25] |
| Q-learning | -179.43 [-269.90,-88.95]; .0001032; [-269.61,-88.36] | -1008.97 [-1070.47,-947.47]; <.001; [-1068.89,-947.76] | 829.54 [710.05,949.04]; <.001; [711.78,949.42] |

Table 3 and Figure 2 reveal that the positive absolute retention advantage does not imply that technological change increases the value of experience. All downgrades erode relative experience value, whereas upgrades have heterogeneous effects across opponents. TFT exhibits negative directional asymmetry despite a larger raw ERE in A1 than A2. Because WSLS is also history-dependent, the negative upgrade contrasts for TFT and Q-learning cannot be generalized to all history-sensitive opponents. Differences in payoff scale across H further complicate comparisons of raw profit levels. The no-shock contrasts consequently provide a distinct economic interpretation of the transition.
### 6.3 Scale normalization (post hoc descriptive analysis)

A higher H mechanically increases gross production returns, so raw ERE contrasts combine scale and strategic effects. As a transparent common benchmark, divide each scenario's mean ERE by $KR(H_{post})$, where $R(H)=Hm^2/(9B)$ is the mutual nonadoption payoff per decision. This is also equivalent, up to a constant, to normalization by production cycles. Define $e_a=100 ERE_a/[KR(H_{post,a})]$. The normalized contrasts are $e_{A1}-e_{A0}$, $e_{A2}-e_{A3}$, and their difference, in percentage points. Recover the control means exactly by $ERE_{A0}=ERE_{A1}-C_{up}$ and $ERE_{A3}=ERE_{A2}-C_{down}$ from the unrounded archived statistics. No simulation or new inference is required.

**Table 5. Retention advantage as percent of target-regime cooperative payoff benchmark; contrasts in percentage points.**

| Opponent | A0 / R3 | A1 / R4 | A2 / R3 | A3 / R4 | Normalized up | Normalized down | Normalized asymmetry |
|---|---:|---:|---:|---:|---:|---:|---:|
| AllC | 4.277 | 9.556 | 0.824 | 9.564 | 5.279 | -8.740 | 14.019 |
| AllD | 1.425 | 6.650 | 0.201 | 6.735 | 5.225 | -6.534 | 11.759 |
| TFT | 6.068 | 2.486 | 1.913 | 2.258 | -3.582 | -0.345 | -3.237 |
| WSLS | 7.229 | 6.431 | 2.529 | 8.521 | -0.798 | -5.992 | 5.194 |
| Grim-like | 1.424 | 6.641 | 0.197 | 6.735 | 5.216 | -6.538 | 11.754 |
| Q-learning | 2.837 | 1.497 | 1.314 | 4.533 | -1.340 | -3.219 | 1.878 |

The normalized upgrade contrasts remain positive for AllC, AllD and Grim-like, but become negative for WSLS as well as TFT and Q-learning. Downgrade contrasts remain negative for all opponents. Thus the raw positive WSLS upgrade contrast is sensitive to scale normalization, whereas the broad heterogeneity and downgrade erosion persist. This is a post hoc descriptive transformation, not a new confirmatory test: the original Holm results do not automatically apply to the rescaled contrasts. The benchmark removes proportional H scaling but cannot isolate a pure behavioral effect, because the fixed fee and equilibrium incentives also change relative to gross returns. Table 2's S3-relative percentages answer a different question using realized reset profits rather than a common theoretical benchmark.

### 6.4 Profit versus adaptation
Against Q-learning in A1, the retention advantage is 425.89, yet the RMST point estimates are approximately 5123 versus 5055 rounds, with censoring rates of 15.96% versus 18.80% (S1/S3). This pattern illustrates a descriptive dissociation between transition profit and recovery to the reference. It does not establish a statistically significant paired speed reversal. In particular, proximity to S4 profit cannot be interpreted as policy convergence. Table 4c and Figure 4 report the corresponding recovery measures across opponents.

## 7. Mechanisms: Strategic Inertia, Regret, and Policy Decomposition
### 7.1 Policy persistence and regret
**Table 4a. Strategic inertia and regret** (Main artifact 15871279631, K1000 means):
| Opponent | A1 M1 S1/S3 | A2 M1 S1/S3 | A1 stability S1/S3 | A2 stability S1/S3 | A1 TLR S1/S3 | A2 TLR S1/S3 | suitability loss A1/A2 |
|---|---|---|---|---|---|---|---|
| AllC | .0000/.2262 | .1701/.2283 | 1/.7619 | .8209/.7597 | 3.1038/53.0002 | 10.7745/17.6761 | 2.0276/-2 |
| AllD | .0003/.2266 | .1885/.2296 | .9997/.7615 | .8015/.7583 | 2.6437/37.3592 | 3.7669/5.8926 | 2.1841/-1.7778 |
| TFT | .0006/.4658 | .3405/.4624 | .9994/.4974 | .6415/.4995 | 2.4760/11.6799 | 22.8254/31.1859 | -8.9903/12.2122 |
| WSLS | .0010/.4607 | .3523/.4560 | .9989/.5041 | .6292/.5055 | 28.9073/55.5057 | 19.9368/33.6284 | 19.6402/2.7216 |
| Grim-like | .0003/.4040 | .1897/.4072 | .9996/.3878 | .8003/.3844 | 2.7103/37.3661 | 3.7681/5.8926 | 2.2691/-1.7778 |
| Q-learning | .0100/.4665 | .3437/.4740 | .9895/.4959 | .6382/.5005 | NA | NA | NA |

The WSLS upgrade makes the distinction between transition value and optimality concrete. The cooperation threshold rises from 0.4615 to 2.4545, above the maintained discount factor of 0.95, and the stationary infinite-horizon dynamic best response changes from CDDC to DDDD. Yet S1 exhibits greedy stability of 99.89% and transitional regret of 28.91, while S3 incurs regret of 55.51. The retained learner earns 1,829.23 more cumulative payoff units over the first 1,000 rounds. This pattern is consistent with the cost of rebuilding value estimates from zero outweighing the benefit of abandoning the old policy over the transition horizon. The regret and ERE measures use different discounting conventions, so their magnitudes cannot be directly equated or interpreted as a causal decomposition of exploration costs.

Suitability measures the change in the discounted DBR gap of the frozen old policy across regimes; a positive value indicates deterioration. It is not defined against an adaptive opponent. WSLS in A1 exhibits the strongest positive suitability loss despite near-complete policy persistence and positive ERE. This combination illustrates the central distinction of the paper: retaining a suboptimal policy can outperform cold reset. TLR is lower for S1 than S3 across stationary cells, but remains nonzero. Greedy stability measures preservation of statewise argmax sets rather than the frequency of identical realized actions, and M1 is not a distance to DBR. Figure 3 illustrates the association between persistence and transition value without identifying a causal effect of inertia. The evidence supports H1 descriptively in selected cells, not universally, and is consistent with P3 in the WSLS case. H3 remains untested because learning and exploration parameters are fixed. The directional heterogeneity supports H4 without establishing hysteresis.
### 7.2 Frozen policy decomposition
**Table 4b. Frozen-policy decomposition.** Means at K1000, direct shared by branches; adaptation is endpoint frozen policy pair value minus old pair value in target regime. Total is sum, not realized ERE.
| Opponent | A1 direct | A1 adaptation S1/S3 | A2 direct | A2 adaptation S1/S3 |
|---|---:|---:|---:|---:|
| AllC | 11009.7293 | 0/-2700.7992 | -11011.1111 | -674.7199/-909.1515 |
| AllD | 8890.8435 | -.7304/-1880.8973 | -8911.1111 | -249.3423/-304.8653 |
| TFT | 7545.3893 | .8369/-702.4579 | -7700.7918 | -549.5760/-1004.7370 |
| WSLS | 8015.1691 | 1.5496/-1801.0122 | -9133.0072 | -360.1441/-992.4890 |
| Grim-like | 8886.5455 | 1.4571/-1875.7927 | -8911.1111 | -250.8884/-304.8653 |
| Q-learning | 8095.4736 | -37.0018/-512.0813 | -8595.3208 | 973.9960/654.2333 |

The frozen-policy decomposition in Table 4b separates the direct payoff effect of changing the regime from the value change associated with the endpoint policy pair. Because the latter includes opponent responses, it neither isolates a causal memory mechanism nor reconstructs realized ERE. In A1, the S1 adaptation component is small relative to the direct effect. In A2, policy changes are larger; against Q-learning, positive adaptation partially offsets the negative direct shock.

The decomposition complements the retention comparison by showing how frozen policy pairs respond to the payoff mapping and how endpoint policy changes modify that response. It cannot establish that a particular rival characteristic causes the observed erosion of retention value.
**Table 4c. Adaptation lag and censoring**

| Opponent | A1 RMST S1 / S3 | A2 RMST S1 / S3 | A1 censor S1 / S3 | A2 censor S1 / S3 |
|---|---:|---:|---:|---:|
| AllC | 602 / 3786 | 600 / 1550 | 0% / 0% | 0% / 0% |
| AllD | 647 / 3824 | 600 / 600 | 0% / 0% | 0% / 0% |
| TFT | 600 / 1493 | 2411 / 5200 | 0% / 0% | 0% / 22.73% |
| WSLS | 939 / 4003 | 2272 / 4132 | 0% / 7.31% | 0% / 11.02% |
| Grim-like | 653 / 3826 | 600 / 600 | 0% / 0% | 0% / 0% |
| Q-learning | **5123 / 5055** | 1199 / 2594 | **15.96% / 18.80%** | 2.47% / 6.36% |

## 8. Discussion, Managerial Implications, and Limitations
Strategic experience remains a private transition asset relative to cold reset in all primary mean comparisons, even though technological change can erode its relative value and persistent policies can incur regret against DBR. The results distinguish the economic value of retaining learned information from the optimality of the policy that information supports. They also show why transition profitability and recovery to a reference should be treated as separate outcomes.

For managers deploying learning-based quantity or pricing systems, the relevant decision is not simply whether the legacy policy is optimal. A reset may sacrifice economically useful information even when the target-regime best response differs. Evaluation should therefore compare retention with cold reset, assess regret against an applicable target-policy benchmark, and monitor recovery separately from cumulative profit. The raw and normalized contrasts further suggest that evaluation across technology cycles should distinguish payoff scale from relative retention value. Against TFT and another learner the raw upgrade contrast is negative, and WSLS joins these cases after normalization; this heterogeneity is consistent with strategic interaction shaping transition returns, but does not identify a causal effect of responsiveness. The Q-learning upgrade illustrates descriptively why higher profit need not imply faster recovery. These findings motivate diagnostic comparisons, not a recommendation for an untested hybrid reset strategy.

The analysis is limited to a stylized duopoly and fixed learning parameters, without external validation. The RMST comparisons lack a direct paired contrast test, and H3 cannot be assessed through parameter variation in the present design. These limitations delimit the interpretation of the findings; future extensions are not evidence for the current claims.
## Data and code availability
Release main3b-v1.0.0; run 47358306793; source ff797ab891fa9fcc6800d7a50ec6226a643d1d0f; artifact 15871279631. Phase 3 closure and evidence ledger in docs. Pilot archive: https://github.com/PhuocTri1603/strategic-ai-repeated-competition/releases/tag/pilot-3a-v1.0.0. Main archive: https://github.com/PhuocTri1603/strategic-ai-repeated-competition/releases/tag/main3b-v1.0.0.

## Figures generated from archived Main 3B data

**Figure 1. ERE(1000) in A1 and A2, with marginal 95% t intervals.** The unit is cumulative model payoff, not percent or monetary currency.

![Figure 1 — ERE 1000](figures/figure1_ere.png)

**Figure 2. Technology-shock-adjusted ERE contrasts.** Separate Holm multiplicity families; horizontal errors show marginal 95% t intervals, not an interval for the difference between scenarios beyond the specified C_asym contrast.

![Figure 2 — Shock-adjusted contrasts](figures/figure2_controls.png)

**Figure 3. Strategic inertia versus value of experience.** M1 measures the state-averaged distance from the pre-shock policy, and does not measure distance to DBR. A1 and A2 use different y-level payoff regimes.

![Figure 3 — Policy distance and ERE](figures/figure3_inertia.png)

**Figure 4. Adaptation RMST and right-censoring.** Upper panels show group-specific marginal 95% intervals; lower panels show the proportions not meeting the S4 profit-window criterion by 10,000 rounds. The figure does not test a paired RMST difference, and proximity to S4 profit is not policy convergence.

![Figure 4 — RMST and censoring](figures/figure4_rmst.png)

## Technical Appendix

### Measurement and decomposition

For seed $r$, define $D_r(K)=\sum_{t=1}^K(\pi_{S1,r,t}-\pi_{S3,r,t})$. ERE is the mean of these paired differences. M1 is $\frac14\sum_s|p_{D,K}(s)-p_{D,pre}(s)|$. M3 compares finite-horizon DBR with discounted learner returns under matched initial state and opponent. For frozen policy pairs $p_o,p_n$ and regimes $\theta_o,\theta_n$, the direct component is $V(p_o,\theta_n)-V(p_o,\theta_o)$ and adaptation is $V(p_n,\theta_n)-V(p_o,\theta_n)$. Their sum telescopes to the total frozen-policy value change. This identity does not equate the decomposition with realized ERE. M2 uses the sustained profit-window criterion in Section 5; RMST integrates the survival function through the censoring horizon. The paired standard error is $s_D/\sqrt{N}$; resampling is at seed-block level. See the frozen specification and Phase 3 protocol for implementation details.

## Appendix A. Transparency
The Phase 3 evidence ledger records 30 successful jobs, 2750 seeds, 275 raw TARs and 333 assets, 66 statistical and 48 RMST checks. These are archived audit claims, not a fresh independent raw replay. WSLS A1 half-width 100.2136 exceeds 100 by 0.21%; no additional seeds. RMST contrasts descriptive; H3 untested. The mechanism is consistent with avoiding relearning costs, but exploration cost is not separately identified. Figures are generated from archived summaries only. A line-by-line comparison of 264 manuscript values in Tables 2, 3, 4a and 4b with archived audit CSVs identified a single error in Table 3, Q-learning C_asym bootstrap upper bound: manuscript previously printed 948.42, correct archive value is 949.4184 (reported 949.42). The 48 group estimates for Table 4c match archived survival and events summaries to manuscript rounding. Table 1 uses exact locked algebra and Phase 1 DBR rather than simulation. Audit details: docs/PHASE4_FINAL_CSV_AUDIT.md.

## References
- Friedman, J.W. (1971). A Non-cooperative Equilibrium for Supergames. Review of Economic Studies 38(1), 1–12. https://doi.org/10.2307/2296617
- Abreu, D. (1988). On the Theory of Infinitely Repeated Games with Discounting. Econometrica 56(2), 383–396. https://doi.org/10.2307/1911077
- Nowak, M. & Sigmund, K. (1993). A strategy of win-stay, lose-shift that outperforms tit-for-tat in the Prisoner's Dilemma game. Nature 364, 56–58. https://doi.org/10.1038/364056a0
- Nowak, M., Sigmund, K. & El-Sedy, E. (1995). Automata, repeated games and noise. Journal of Mathematical Biology 33, 703–722. https://doi.org/10.1007/BF00184645
- Posch, M. (1999). Win–Stay, Lose–Shift Strategies for Repeated Games—Memory Length, Aspiration Levels and Noise. Journal of Theoretical Biology 198(2), 183–195. https://doi.org/10.1006/jtbi.1999.0909
- Watkins, C.J.C.H. & Dayan, P. (1992). Q-learning. Machine Learning 8, 279–292. https://doi.org/10.1007/BF00992698
- Calvano, E., Calzolari, G., Denicolò, V. & Pastorello, S. (2020). Artificial Intelligence, Algorithmic Pricing, and Collusion. AER 110(10), 3267–3297. https://doi.org/10.1257/aer.20190623
- Taylor, M.E. & Stone, P. (2009). Transfer Learning for Reinforcement Learning Domains: A Survey. JMLR 10, 1633–1685. https://www.jmlr.org/papers/v10/taylor09a.html
- Levitt, B. & March, J.G. (1988). Organizational Learning. Annual Review of Sociology 14, 319–340. https://doi.org/10.1146/annurev.so.14.080188.001535
- March, J.G. (1991). Exploration and Exploitation in Organizational Learning. Organization Science 2(1), 71–87. https://doi.org/10.1287/orsc.2.1.71
- Levinthal, D.A. & March, J.G. (1993). The Myopia of Learning. Strategic Management Journal 14(S2), 95–112. https://doi.org/10.1002/smj.4250141009
- Posen, H.E. & Levinthal, D.A. (2012). Chasing a Moving Target: Exploitation and Exploration in Dynamic Environments. Management Science 58(3), 587–601. https://doi.org/10.1287/mnsc.1110.1420
- Tsang, E.W.K. & Zahra, S.A. (2008). Organizational Unlearning. Human Relations 61(10), 1435–1462. https://doi.org/10.1177/0018726708095710

Reference verification scope: Phase 1 register includes 11 directly inspected records/excerpts and two indirect content citations (Nowak et al. 1995; Levitt and March 1988). Bibliographic metadata for Nowak et al. (1995), Posch (1999) and Tsang and Zahra (2008) was independently rechecked from journal/publisher/index records in Phase 4, without asserting full-text analysis; the other reference records retain their Phase 1 verification depth. See docs/LITERATURE_NOVELTY_REVIEW.md.

