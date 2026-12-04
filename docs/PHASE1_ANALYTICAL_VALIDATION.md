# Phase 1 — consolidated analytical validation and handover
Date: 2026-12-04. Status: technical documentation complete (8/9 milestones); researcher approval pending. Phase 2 NOT authorized. This report supersedes the earlier partial-pass report and updates validation status only; it does not amend the frozen D1–D7 specification.

## 1. Frozen design
Canonical [D1–D7 specification](PAPER2_THEORETICAL_SPECIFICATION_v1.0.md), blob 6246251053008bc359f05f7734f45630d75e6c6b, remains unchanged. Two symmetric Cournot firms choose AI adoption (C=0, D=1), then produce at the interior stage equilibrium. H production cycles per decision round, one fee, no carryover. m=8, B=1, d=1, F=10; H=3 or 4 in the controlled baseline. Discount gamma=19/20=.95 per decision round, alpha=.10, epsilon=.05, uniform tie-breaking, zero Q initialization, random first round without update. Four public memory-one states CC, CD, DC, DD; eight focal Q entries. No convergence assumption.
Six opponents: AllC, AllD, TFT, WSLS, Grim-like memory-one, Q-learning memory-one. A0 3→3, A1 3→4, A2 4→3, A3 4→4; symmetric permanent unannounced shock at round 10001, 10000 pre and 10000 post rounds. S1 retains focal Q; S3 resets only focal Q at matched history, current state and opponent state, common random streams; opponent continues normally. S4 independently trained target-regime reference with equal training budget, not a matched branch. Primary ERE(1000) is expected undiscounted focal profit difference S1 minus S3 over first 1000 post-shock rounds. No-shock contrasts ERE(A1)-ERE(A0), ERE(A2)-ERE(A3). No new parameters or strategies. No simulation engine commissioned or executed in this handover.

## 2. Exact payoff and equilibrium validation
q_i=(m+2da_i-da_j)/(3B); profit=HBq_i²-Fa_i.
| H | T | R | P | S |
|---|---|---|---|---|
| 3 | 70/3 | 64/3 | 17 | 49/3 |
| 4 | 310/9 | 256/9 | 26 | 196/9 |

Strict PD T>R>P>S iff H in (45/16,90/17), approximately (2.812500,5.294118) for baseline. Joint strict PD and auxiliary 2R>T+S iff H in (45/16,30/7), approximately (2.812500,4.285714). Both baseline H satisfy both; H=5 satisfies strict PD but not auxiliary condition. Endpoints excluded.

Independent local execution of [validate_memory1.py](../analysis/validate_memory1.py) used exact rational arithmetic and deterministic path/cycle valuation. At each H all 256 ordered pure memory-one pairs and 2048 unilateral deviation inequalities were checked (4096 total). State order CC, CD, DC, DD. All assertions passed.
| H | Symmetric equilibrium pairs | Minimum exact deviation margins |
|---|---|---|
| 3 | AllD, WSLS, Grim-like | AllD and Grim-like 2/3; WSLS 127/60 |
| 4 | AllD, Grim-like | Both 38/9 |

WSLS gamma threshold (T-R)/(R-P): 6/13 at H3, 27/11 at H4. Grim-like threshold (T-R)/(T-P): 6/19 at H3, 27/38 at H4. At gamma=.95 H thresholds are 3510/1043≈3.365292 and 1800/359≈5.013928 respectively. P1 and P2 established for specified policies; WSLS loses symmetric equilibrium feasibility from H3 to H4 while Grim-like retains it. No enumeration of mixed or longer-memory equilibria; Grim-like is not original Grim Trigger. Source commit bcf9fd815590ba46807062e349d45ba8aa0f43b6; current blob 9778671866924ffaf3cc704f8b21eeec08f53435.

## 3. Dynamic best response (DBR)
[validate_dbr.py](../analysis/validate_dbr.py) evaluates 16 deterministic focal policies against each of 16 stationary deterministic opponents at both H using exact Fraction arithmetic and gamma=19/20. 512 policy evaluations, 2048 state values, 256 Bellman action candidates. Optimality checked simultaneously at all four states; global optimal policies identified by equality to optimal value vector. Opponent TFT in focal coordinates CCDD. DBR is not valid as a four-state exact benchmark against adaptive Q-learning opponents. Finite-horizon regret requires matched horizon, discount, initial state and opponent; infinite-horizon values here validate analytical benchmark, not realized regret.

| Baseline opponent | H3 optimal focal policy | H4 |
|---|---|---|
| AllC | DDDD | DDDD |
| AllD | DDDD | DDDD |
| TFT | CCCC | CCCC |
| WSLS | CDDC | DDDD |
| Grim-like | CDDD | CDDD |
| Q-learning | Unsupported | Unsupported |

Five of 64 opponent-state comparisons change optimal action C→D: CCDC at CC, CD, DD; CDDC at CC, DD. This establishes changes in optimal responses, not learned inertia or negative transfer.
All four files archived at commit 4b433a091d2ec7c1b426f7d7c6e8b1d7c3794710. Previous execution reproduced all three CSV byte hashes; previous post-commit SHA256 verification matched. This handover reread current main blobs and row counts, not a new execution.
| CSV | Data rows | SHA256 |
|---|---:|---|
| [dbr_values.csv](../results/analytical/dbr_values.csv) | 128 | 8b45ad420d612977f663ee5af511e20ee5d6149145b40ab11913722517b03d61 |
| [dbr_policies.csv](../results/analytical/dbr_policies.csv) | 32 | 26d0d51d2e993ff30a20dab20691cfdc9173863b55c68e78db84ae44a44c54ba |
| [dbr_policy_changes.csv](../results/analytical/dbr_policy_changes.csv) | 64 | d7ba3fc0d45dccbad2910ead03744e1cd277a28292305ce5f3c920e67cb5b696 |

## 4. Axelrod inventory
[Audit](AXELROD_INVENTORY_AUDIT.md), [inventory CSV](AXELROD_STRATEGY_INVENTORY.csv), [dependency lock](../analysis/requirements-inventory.lock.txt); commit 39541d7, Actions run 47311584912. Axelrod 4.14.0, 245 entries (243 library, two custom specification entries), A=2 B=9 C=26 D=207 E=1. Passed uniqueness, version and six-baseline presence. Library names Cooperator, Defector, TitForTat, WinStayLoseShift; custom GrimLikeMem1 and QLearningMem1. Inventory is not behavioral validation or implementation of custom agents; initial actions and exact variants still require documentation. No full-roster experiment or dependency optimization authorized.

## 5. Paper 1 provenance
[Audit](PAPER1_PROVENANCE_AUDIT.md), commit 961282ae769d. Uploaded archive: 282/282 manifest entries match SHA256 and size; 10/10 nested ZIP CRC pass. Historical tournament commit 10e156af4454a9d72d6644c543563105ace9e5bb, pairwise commit 1aed4e76211d6327d953f848640f2c3c255513d8, release snapshot 7f61271e3c622513dde7b7af48c2e1187770589c. Historical engine blobs match archive. Uploaded 28-page manuscript Table 2.1 and engines agree with D2; earlier H4 P=25.444444 and S=21.222222 unsupported by inspected sources. Correct P=26, S=196/9. Selected Tables 4.1, 4.2, 4.11 independently recalculated. 182/182 archive audit checks passed but some inherit earlier audit cells. No full simulation rerun.
Limitations: remote Zenodo DOI 10.5281/zenodo.24419650 and SSRN PDF byte identity not independently confirmed; two 28-page PDF builds have different checksums but selected substantive results agree; Table 4.5 H4 -1.4164 vs recalculated -1.4164546296 (standard rounding -1.4165), absolute discrepancy within approved 0.0001 tolerance. Original run/artifact server lineage, exact bootstrap replay and figure pixel comparison not independently rechecked. These are residual provenance limitations, not evidence of a D2 discrepancy. Researcher must explicitly accept residual limits or require resolution before closure.

## 6. Literature and novelty
[Targeted review](LITERATURE_NOVELTY_REVIEW.md), commit 20cea923fe9d71186e4e679a6fbfa411477754ca, blob f923a8983f64da340d7119d6d7b37190db844b5d. Five streams: repeated games/oligopoly, RL in games, nonstationary/transfer learning, organizational learning, organizational unlearning. Register records 13 references: 8 abstract/metadata, 3 selected full-text excerpts, 2 indirect/prior-review. These are recorded verification levels, not newly verified in this handover. Posen & Levinthal (2012) dynamic bandit versus Calvano et al. (2020) repeated pricing Q-learning frames the proposed integration. P1–P2 and DBR analytical foundation; P3, H2, H4 candidate contributions; H1 supporting, H3 explanatory without directional assumption. No empirical finding of negative transfer, hysteresis or organizational unlearning; reset Q is a model intervention. Targeted review is not exhaustive novelty proof. Full-text core comparisons, indirect references and recent MARL/negative-transfer/reset studies remain publication follow-ups.

## 7. Outstanding operational decisions and gate
Before implementation document fixed-opponent initial actions and exact variants; before relevant pilot/main analysis resolve S4 averaging window and event timestamp, primary testing family membership, economic precision h and main N, S4 uncertainty treatment, alternative initialization, cycle discount beta and robustness seed budget. Preserve approved D7 sequencing and provisional sample size. No expansion of D1–D7. Historical pending notes in frozen specification remain untouched; this report and linked audits update their status.

| Milestone | Status |
|---|---|
| 1 Frozen D1–D7 | Complete |
| 2 Payoff and memory-one validation | Complete |
| 3 Axelrod inventory | Complete within inventory scope |
| 4 Paper 1 provenance | Complete within local scope; residual remote limitations disclosed |
| 5 DBR validation and archive | Complete |
| 6 Targeted literature verification | Complete within documented scope |
| 7 Literature review archive | Complete |
| 8 Consolidated report | Complete upon commit and readback |
| 9 Researcher approval | Pending |

Recommendation: analytical handover ready for researcher review, conditional on acceptance of stated residual limitations. No automatic closure or Phase 2 authorization. Researcher alone approves closure and authorizes next phase; no simulation engine, new parameters, or strategy expansion in this report.
