# Literature and novelty review — Paper 2
Date: 2026-12-04. Phase 1 targeted literature review; not a systematic review or empirical findings. Frozen D1–D7 unchanged.

## 1. Five literature streams

### Repeated games and oligopoly
Friedman (1971) establishes the supergame perspective on oligopoly; Abreu (1988) develops discounted repeated-game equilibrium and penal-code theory. These are the foundations for incentive constraints, not claims of new repeated-game theory. Nowak and Sigmund (1993) motivate WSLS through error correction and exploitation of unconditional cooperation. Posch (1999) explicitly studies WSLS in changing games, so changing-game adaptation is not an unexplored topic. Nowak, Sigmund and El-Sedy (1995), Automata, repeated games and noise, is a supplementary finite-strategy precedent (indirect citation; not independently reopened). Paper 2 specializes incentive constraints to technology-dependent Cournot adoption payoffs, holding strict PD ordering fixed. At gamma=.95 the WSLS and Grim-like thresholds are H=3.365292 and 5.013928 respectively. H=3 to 4 removes symmetric WSLS equilibrium feasibility but not Grim-like feasibility. Grim-like is memory-one, not original Grim Trigger. Enumeration covers 256 pure pairs, not all equilibria.

### Reinforcement learning in games
Watkins and Dayan (1992) establish tabular Q-learning and convergence under controlled Markov conditions, repeated sampling and suitable learning-rate schedules. These conditions do not imply convergence with constant alpha or adaptive opponents. Calvano et al. (2020) demonstrate learned supracompetitive pricing with punishment and recovery in repeated oligopoly. Paper 2 studies adoption rather than price choice and a permanent payoff shock rather than primarily collusion formation. High profit or RI alone does not establish collusion. DBR is exact only against known stationary memory-one opponents, with matched horizon, state and discount for regret. It is not a benchmark against an adaptive Q learner.

### Non-stationary learning and transfer
Taylor and Stone (2009) survey reuse of experience across related RL tasks. Retaining Q-values is not itself novel. Here the economic question is whether retention helps or harms focal profit after technology changes both firms' incentives. Positive and negative transfer are relative to the specified reset comparator, not universal properties of a learned policy. Adaptive opponents introduce endogenous nonstationarity in addition to the exogenous shock. Recent nonstationary MARL and reset/retraining literature remains a targeted follow-up before journal submission; this review does not establish priority.

### Organizational learning
Levitt and March (1988) connect historical experience to routines (prior review; indirect in this pass). March (1991) explains why exploitation may dominate exploration in the short run while impairing longer-run adaptation. Levinthal and March (1993) identify temporal, spatial and failure-related learning myopia. Posen and Levinthal (2012) show in a dynamic bandit framework that environmental change can erode the value of both existing knowledge and new search, so more exploration need not be optimal. These precedents rule out claiming that experience becoming a liability or the exploration tradeoff is new. Paper 2 adds strategic interdependence and an explicit economic payoff mapping.

### Organizational unlearning
Tsang and Zahra (2008) distinguish unlearning from learning and discuss organizational mechanisms for discarding routines. Resetting a focal Q-table is a controlled micro-level intervention, not a complete representation of organizational unlearning, routines, institutions or psychological competency traps. Transition costs and benefits are measured in model profit, not observed organizational costs.

## 2. Core comparison
| Dimension | Posen & Levinthal (2012) | Calvano et al. (2020) | Paper 2 |
|---|---|---|---|
| Central question | Adaptation to moving target | Algorithmic collusion | Strategic adaptation after technology shift |
| Environment | Dynamic multiarmed bandit | Repeated price oligopoly | Repeated Cournot adoption |
| Strategic opponent | Not explicit in canonical bandit | Yes | Yes |
| Learning | Experiential search | Q-learning | Memory-one Q-learning |
| Change | Moving option rewards | Baseline repeated competition; robustness to uncertainty | Permanent unannounced H shock |
| Experience | Value of existing knowledge and exploration | Learned pricing policies | Retain vs reset focal Q |
| Exploration | Tradeoff under turbulence | Decaying exploration in baseline (prior review; detailed schedule not reverified here) | Constant epsilon |
| Outcome | Adaptation performance | Prices, punishment, cooperation | ERE, TLR, adaptation lag |
| Matched retain/reset | Not identified as central in accessible abstract | Not identified as central in accessible abstract | Primary intervention |

The comparison is a positioning synthesis, not a full-text exclusion test. The accessible abstracts support the central distinctions; detailed protocol comparisons require full-text confirmation before publication.

## 3. Preliminary novelty matrix
| Item (frozen meaning) | Theoretical | Mechanism | Methodological |
|---|---|---|---|
| P1 technology changes cooperative equilibrium feasibility within strict PD | Specific comparative statics, proved for WSLS | Foundation | Low |
| P2 punishment mechanisms have distinct thresholds | Specific comparative statics | Useful mechanism | Low |
| P3 adaptive agents may retain formerly suitable policies | Supporting | High potential, untested | Matched intervention useful |
| H1 previously learned policies may become less suitable within same game class | Established conceptual basis | Useful | Supporting |
| H2 retained experience may cause negative transfer | Established concept | High potential, untested | High potential in this economic setting |
| H3 learning and exploration rates affect lag and loss | Established tradeoff | Supporting, no assumed direction | Low |
| H4 adaptation may differ across shock directions | Further comparison needed | High potential, untested | Useful reverse-shock design |

Ratings are qualitative judgments, not bibliometric results. P1–P2 and DBR are analytical foundations; P3, H2 and H4 are the main candidate contributions. DBR enumeration yields five of 64 state/opponent comparisons changing optimal action C to D, including WSLS CDDC to DDDD; this is not evidence of learned inertia. H1–H4 require Phase 3 evidence.

## 4. Identification and interpretation
S1 retains focal Q; S3 resets focal Q to zero at identical pre-shock history, current state and opponent state, with common random streams. Opponent continues normally. Primary estimand:

$$ERE(K)=\mathbb{E}[\sum_{k=1}^{K}(\pi_k^{S1}-\pi_k^{S3})].$$

Positive ERE indicates benefit of retention, negative ERE indicates cost relative to reset. Primary K=1000. No-shock controls distinguish ordinary reset effects from shock-associated effects: ERE(A1)-ERE(A0) and ERE(A2)-ERE(A3). S4 is independently trained target-regime reference, not a matched-history branch or proof of convergence. The intervention estimates the total focal retention effect including subsequent opponent responses; it does not isolate a psychological mechanism or separately identify exploration scarcity. DBR regret is finite-horizon discounted, ERE undiscounted. Reverse shocks can reveal asymmetric adaptation; different target payoffs and policies can themselves generate asymmetry. Do not label asymmetry hysteresis without evidence of persistent history dependence under comparable conditions.

## 5. Proposed positioning paragraph
Existing research on organizational adaptation emphasizes that environmental change can alter both the value of accumulated knowledge and the returns to further exploration (Levitt and March, 1988; Posen and Levinthal, 2012). Research on reinforcement learning in repeated oligopolistic competition, meanwhile, demonstrates that adaptive algorithms can develop strategically interdependent policies, including cooperation sustained through punishment mechanisms (Calvano et al., 2020).

Building on these streams, this study investigates how accumulated strategic experience affects firms' adaptation following a technological regime shift that changes economic incentives without changing the ordinal classification of the stage game. The analytical framework connects technology-dependent payoffs to cooperative equilibrium feasibility and dynamic best responses. The computational design then compares experience retention with value-function resetting under matched pre-shock histories.

The proposed contribution is not the general observation that environmental change can undermine existing knowledge, nor the use of reinforcement learning in oligopolistic competition. Rather, it is the integration of economic incentive changes, strategic interdependence, and the transitional economic value of accumulated experience within a controlled repeated-game framework. Whether this integration reveals systematic negative transfer or asymmetric adaptation remains an empirical question.

## 6. Reference register and verification depth
A = abstract or publisher/index record inspected directly in this pass; E = selected full-text excerpts inspected, not entire article; I = indirect/prior-review citation, not independently reopened in this pass. No source is claimed fully read in this pass.

| Reference | Source | Depth |
|---|---|---|
| Friedman, J.W. (1971). A Non-cooperative Equilibrium for Supergames. Review of Economic Studies 38(1), 1–12. | https://doi.org/10.2307/2296617 | A (EBSCO record) |
| Abreu, D. (1988). On the Theory of Infinitely Repeated Games with Discounting. Econometrica 56(2), 383–396. | https://doi.org/10.2307/1911077 | A (RePEc and JSTOR metadata) |
| Nowak, M. & Sigmund, K. (1993). A strategy of win-stay, lose-shift that outperforms tit-for-tat in the Prisoner's Dilemma game. Nature 364, 56–58. | https://doi.org/10.1038/364056a0 | A |
| Nowak, M., Sigmund, K. & El-Sedy, E. (1995). Automata, repeated games and noise. Journal of Mathematical Biology. | https://homepage.univie.ac.at/karl.sigmund/JMB95b.pdf | I; bibliographic details require recheck |
| Posch, M. (1999). Win–Stay, Lose–Shift Strategies for Repeated Games—Memory Length, Aspiration Levels and Noise. Journal of Theoretical Biology 198, 183–195. | https://doi.org/10.1006/jtbi.1999.0909 | A |
| Watkins, C.J.C.H. & Dayan, P. (1992). Q-learning. Machine Learning 8, 279–292. | https://doi.org/10.1007/BF00992698 | E (introduction and theorem, PDF excerpts) |
| Calvano, E., Calzolari, G., Denicolò, V. & Pastorello, S. (2020). Artificial Intelligence, Algorithmic Pricing, and Collusion. AER 110(10), 3267–3297. | https://doi.org/10.1257/aer.20190623 | A |
| Taylor, M.E. & Stone, P. (2009). Transfer Learning for Reinforcement Learning Domains: A Survey. JMLR 10, 1633–1685. | https://www.jmlr.org/papers/v10/taylor09a.html | A |
| Levitt, B. & March, J.G. (1988). Organizational Learning. Annual Review of Sociology 14, 319–340. | https://doi.org/10.1146/annurev.so.14.080188.001535 | I |
| March, J.G. (1991). Exploration and Exploitation in Organizational Learning. Organization Science 2(1), 71–87. | https://doi.org/10.1287/orsc.2.1.71 | E (opening section and publisher abstract) |
| Levinthal, D.A. & March, J.G. (1993). The Myopia of Learning. Strategic Management Journal 14(S2), 95–112. | https://doi.org/10.1002/smj.4250141009 | E (opening and concluding excerpts) |
| Posen, H.E. & Levinthal, D.A. (2012). Chasing a Moving Target: Exploitation and Exploration in Dynamic Environments. Management Science 58(3), 587–601. | https://doi.org/10.1287/mnsc.1110.1420 | A; online 2011, issue 2012 |
| Tsang, E.W.K. & Zahra, S.A. (2008). Organizational Unlearning. Human Relations 61(10). | https://doi.org/10.1177/0018726708095710 | A |

## 7. Gate and limitations
Targeted five-stream review and provisional positioning archived for researcher review. No exhaustive novelty claim, no systematic search protocol, no claim of full-text verification. Before manuscript submission, revisit full texts of core comparison papers, indirect references, recent nonstationary MARL/negative transfer/reset studies and competing designs. Phase 1 final report and researcher approval remain outstanding. D1–D7, parameters and strategy roster unchanged; Phase 2 not authorized.
