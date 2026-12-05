# Paper 2 — Main 3B economic results (Phase 4 evidence ledger)

**Status:** Main 3B completed, results independently audited at the pooled-summary level. This file interprets the *fixed* Phase 2 model; it does not change the simulation, hypotheses, or pre-registered comparison families. No new simulation requested.

## Provenance and completeness

- GitHub Actions run: https://github.com/PhuocTri1603/strategic-ai-repeated-competition/actions/runs/47358306793, commit `ff797ab891fa9fcc6800d7a50ec6226a643d1d0f`; 30/30 jobs PASS (init, 28 chunks, pool), completed 2026-12-04 18:21 UTC.
- Durable release: https://github.com/PhuocTri1603/strategic-ai-repeated-competition/releases/tag/main3b-v1.0.0, **333 assets**, including **275 contiguous ten-seed raw TARs** (seed range 2001–4750), 28 chunk summary TARs, 28 chunk SHA256SUMS, and the final pooled TAR and SHA256.
- Pooled TAR exact SHA256: `9147122f220d40b3d625c726829d648198db3a15dd0db17c5913e1c6fb7e4a6d`, 19,333,120 bytes. Its Release download and SHA256 check passed in the pool job. The first-party pooled Actions artifact `15871279631` was independently downloaded and examined (SHA256 ZIP `2f569d095d43253f2d55287e0300444cda40e5d67568128a24d495fcc8894e44`).
- Pooled `manifest.json`: exactly 2,750 distinct sorted seeds 2001–4750; eight files internally SHA256 verified with unique record keys. Rows: metrics 528,000; contrasts 66,000; references 33,000; events 132,000; statistics 66; survival 48; diagnostics 528,000; secondary 2,048. These independently checked keys and digests are separate from the successful GitHub job.
- Independent recalculation directly from pooled `contrasts.csv.gz` with original seed-level ordering, NumPy bootstrap indices RNG 20261204, 10,000 resamples: **all 66** means, SDs, SEs, 95% t-CIs, 95% bootstrap CIs, p-values, h=100 required sample sizes, and four-family Holm adjusted p-values matched `statistics.csv.gz` exactly; independent Kaplan–Meier / restricted-mean recomputation of all 48 RMST values from `events.csv.gz` matched `survival.csv.gz` exactly. This tests statistical consistency, not an independent engine replay of 2.31 billion rounds.
- Economic parameters kept locked: m=8, B=1, d=1, F=10, alpha=.10, gamma=.95, epsilon=.05; D8.6 economic precision h=100, N=2750 (not a payoff-model parameter).

## Primary H2: economic value of accumulated experience at K=1,000

ERE = paired cumulative profit(S1 retained Q) − cumulative profit(S3 reset Q), at the same opponent, scenario and seed. Units are model payoff units; AI fee F=10 is in the same units. Percentage = ERE divided by average S3 cumulative profit over 1,000 rounds, not a per-round percentage. All 12 Holm-adjusted p-values are <.05; their 95% t and bootstrap intervals exclude zero.

| Opponent | A1: H3→H4 ERE [95% t-CI] | A2: H4→H3 ERE [95% t-CI] | A1 as F multiples | A2 as F multiples | A1 / mean S3 profit | A2 / mean S3 profit |
|---|---:|---:|---:|---:|---:|---:|
| AllC | 2718.22 [2639.92,2796.52] | 175.74 [149.47,202.02] | 271.82 | 17.57 | 8.61% | 0.79% |
| AllD | 1891.53 [1835.92,1947.13] | 42.97 [34.23,51.72] | 189.15 | 4.30 | 7.89% | 0.26% |
| TFT | 707.01 [676.01,738.00] | 408.01 [356.99,459.03] | 70.70 | 40.80 | 2.57% | 2.10% |
| WSLS | 1829.23 [1729.01,1929.44] | 539.51 [482.71,596.30] | 182.92 | 53.95 | 6.77% | 2.78% |
| Grim-like | 1888.91 [1833.31,1944.52] | 42.08 [33.32,50.83] | 188.89 | 4.21 | 7.88% | 0.25% |
| Q-learning | 425.89 [330.81,520.97] | 280.40 [249.98,310.82] | 42.59 | 28.04 | 1.57% | 1.48% |

**Interpretation:** retention has positive cumulative private economic value in every primary cell, but the magnitude is highly heterogeneous. A1 exceeds A2 in all six opponents in payoff levels; this is a descriptive directional difference, not a normalized proof that the upgrading shock itself *causes* a larger learning advantage, as H4 payoffs are on a different scale from H3.

## No-shock adjusted technology shocks

Controls are **C_up=A1−A0**, **C_down=A2−A3**, **C_asym=C_up−C_down**; all refer to paired ERE differences at K=1000, not to raw firm profits. Every entry listed is Holm significant in its designated 12/6 family.

| Opponent | C_up | C_down | C_asym |
|---|---:|---:|---:|
| AllC | 1805.85 | -2544.57 | 4350.42 |
| AllD | 1587.52 | -1872.78 | 3460.30 |
| TFT | **-587.48** | -234.15 | **-353.33** |
| WSLS | 287.01 | -1884.21 | 2171.22 |
| Grim-like | 1585.02 | -1873.67 | 3458.70 |
| Q-learning | **-179.43** | -1008.97 | 829.54 |

**Critical distinction:** although A1 ERE>0 for TFT and Q-learning, their **C_up<0**: relative to the no-shock baseline, upgrading H3→H4 *reduces* the value of retained experience. Therefore do **not** claim that technological upgrading always strengthens old experience. All six C_down are negative. TFT has **negative C_asym** (despite ERE A1 > ERE A2), refuting any unconditional positive asymmetry claim.

## Adaptation-time evidence (M2; censoring at 10,000)

A recovery event is the third consecutive non-overlapping 200-round window with mean profit within ±5% of the pooled S4 reference. RMST is the restricted mean time to reach this event (lower = faster). These are **descriptive differences** in RMST; no prespecified paired significance test of RMST differences was performed.

| Opponent | A1 RMST S1 / S3 | A2 RMST S1 / S3 | A1 censor S1 / S3 | A2 censor S1 / S3 |
|---|---:|---:|---:|---:|
| AllC | 602 / 3786 | 600 / 1550 | 0% / 0% | 0% / 0% |
| AllD | 647 / 3824 | 600 / 600 | 0% / 0% | 0% / 0% |
| TFT | 600 / 1493 | 2411 / 5200 | 0% / 0% | 0% / 22.73% |
| WSLS | 939 / 4003 | 2272 / 4132 | 0% / 7.31% | 0% / 11.02% |
| Grim-like | 653 / 3826 | 600 / 600 | 0% / 0% | 0% / 0% |
| Q-learning | **5123 / 5055** | 1199 / 2594 | **15.96% / 18.80%** | 2.47% / 6.36% |

**Q-learning A1 special case:** S1 earns **+425.89** more cumulative profit than S3, yet its RMST point estimate is **68.36 rounds longer**, i.e. nominally slower, with nonzero censoring in both groups. This shows profitable legacy Q-values can coexist with slower adaptation under the chosen S4-window criterion. Do not claim a statistically proven RMST reversal without a direct paired uncertainty estimate.

**WSLS A1:** ERE +1829.23 together with RMST 939 versus 4003: retention improves both profitability and measured recovery. Thus WSLS should not be described as a speed/profit reversal in A1.

## M1 and behavior at K=1000 (descriptive checks)

M1 (distance from *original* policy) and AI adoption share, reported S1/S3 at K1000:
- AllC A1: M1 0.0000/0.2262, adoption 0.9747/0.5216; retained focal policy mostly unchanged, whereas reset explores.
- AllD A1: M1 0.0003/0.2266, adoption 0.9691/0.5212; aligns with immediate recognition of the profitable defection against AllD, but cannot by itself prove an unobserved mechanism.
- TFT A1: M1 0.0006/0.4658, adoption 0.1925/0.4996; preservation and reset have different cooperation/defection profiles.
- WSLS A1: M1 0.0010/0.4607, adoption 0.3210/0.3783.
- Q-learning A1: M1 0.0100/0.4665, adoption 0.4814/0.4947.

For equilibrium claims, refer to the Phase 1 exact opponent-specific DBR benchmark and thresholds, not general behavioral labels. In particular, AllC is not a punishment equilibrium and DDDD is a best response to it. Grim-like and AllD can produce similar focal learning outcomes but are not the same opponent strategy. Cumulative ERE is not a direct measure of social welfare.

## Manuscript logic and constraints

1. **H2:** accumulated experience has positive average *private profit* value in 12/12 cells (95% t/bootstrap, family-wise Holm). This does **not** establish shock-specific net positive benefit in every cell.
2. **H4:** raw A1 > raw A2 in all six opponents, but control-adjusted C_asym varies in sign; notably TFT <0. Separate level comparisons across H regimes from properly controlled changes.
3. **P1–P3 and H1/H3:** theoretical thresholds and Phase 1 exact-DBR predictions must be checked against observed adoption/M1/profit and recovery, not treated as empirically re-proven just because the run succeeded.
4. **Profit vs speed:** Q-learning A1 is the main observed dissociation; descriptive RMST difference should not be labeled significant absent matching uncertainty test.
5. No new economic parameters, scenarios, seeds or experiments are authorized for Phase 4. Tables/figures must come from immutable Main 3B files. Statistical audit uses pooled outputs; independent raw engine replay is not claimed.
