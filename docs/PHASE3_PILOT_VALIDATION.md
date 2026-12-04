# Phase 3 — Pilot 3A completion & independent artifact audit
**Audit date:** 2026-12-04  
**Status:** Pilot completed and packaged successfully. **Main 3B remains NOT AUTHORIZED.**

## Source and exact scope
- Workflow [Run #47346037944](https://github.com/PhuocTri1603/strategic-ai-repeated-competition/actions/runs/47346037944); job `145085863488`; GitHub result `completed/success`.
- Run commit `ae1817a9625ae8efb70bb3dd23f02ec268b9a594`; branch `main`.
- 100 independent seed IDs **1001–1100**; six opponents AllC, AllD, TFT, WSLS, Grim-like, Q-learning; scenarios A0–A3; S1/S3 matched branches and S4 independent reference. D1–D7, D8.1–D8.9 and Phase 2 engine are unchanged.
- 17/17 unit tests PASS in 3.820 seconds. Main pilot pipeline `{"simulated_rounds":84000000,"recovered_trajectories":0,"status":"PASS","seconds":1933.778414958,"bytes":395041027,"shards":14408,"blocks":2400,"rounds":84000000}`. Job ran approximately 13:40–14:13 UTC.
- Data: 395,041,027 bytes across 14,408 manifest-declared gzipped shards (14,400 per-seed plus eight summary files), ten TAR seed batches plus one summaries TAR. `precision.json` and `SHA256SUMS` are in the outer ZIP. GitHub artifact `phase3-pilot`, ID **15850336711**, 169,148,439 ZIP bytes; expiry 2026-12-18 14:12:51 UTC.
- Outer ZIP SHA-256 **`042fe1b02b92f909c9a0e856ee2d8bb7b46ce3c68de91697029ef46f5ad33f14`**.

## Independent artifact payload audit (not just CI logs)
Downloaded actual artifact 15850336711 via GitHub connector into an isolated runtime.
1. Recomputed ZIP SHA-256; **exactly matched** GitHub's artifact digest. ZIP CRC test passed.
2. Extracted `SHA256SUMS` and recomputed all **11/11 TAR hashes**, matching independently.
3. Inspected `summaries.tar`; manifest `schema=1,stage=pilot,complete=true`, seed sequence 1001–1100, source commit exactly matches; manifest declares 14,408 shards.
4. Recomputed independent file SHA-256 and byte lengths for **14,400/14,400 per-seed files** (1,440 per batch) and **8/8 summary files**; all match manifest, with zero missing members. Verified independent expected row counts and unique keys for eight summary tables.
5. Summary table row counts: `metrics=19200`, `contrasts=2400`, `references=1200`, `events=4800`, `statistics=66`, `survival=48`, `diagnostics=19200`, `secondary=2048`.
6. Independently recomputed `s_D` (Python sample standard deviation, ddof=1) from the raw `contrasts.csv.gz` rows at `K=1000` for **all 12 primary opponent × scenario combinations** (100 paired seed-level differences each), and independently applied `ceil((1.96*s_D/10)^2)`. **12/12 exactly matched** the `precision.json` values. Sample size **must not** be inferred from individual 10-seed TAR groups.
7. GitHub workflow had already executed `Store.verify` over raw shards checking decompressed rows and uniqueness; this separate download audit recomputed their hashes and sizes, but it did **not** independently reparse all 84 million raw interaction rows. Do not conflate these two evidence levels.

## Pilot primary precision results
Primary contrasts are S1–S3 ERE differences A1 (3→4) and A2 (4→3), at K=1000, in **total cumulative profit units**; `h=10` is the fixed, researcher-approved absolute half-width target. Figures below were independently recalculated from `contrasts.csv.gz`.

| Opponent | s_D A1 | Required N A1 | s_D A2 | Required N A2 |
|---|---:|---:|---:|---:|
| AllC | 1848.7887297559791 | 131307 | 639.5182542944005 | 15712 |
| AllD | 1342.3489223374118 | 69222 | 215.48378019846342 | 1784 |
| Grim-like | 1342.3489223374118 | 69222 | 207.10028096277384 | 1648 |
| Q-learning | 2140.2997146817816 | 175980 | 789.4764754127121 | 23944 |
| TFT | 682.5495089359059 | 17898 | 1236.6974507635355 | 58755 |
| WSLS | 2675.162965610718 | **274924** | 1638.9143843796721 | 103187 |

Max of the twelve `N_required` values and the locked minimum 1,000 gives **274,924 seeds**. This is an **unapproved, calculated precision requirement, not a scheduled Main experiment**. The unusually high N arises from estimated variance relative to `h=10`, not automatically a simulation error or evidence for/against H2.

### Scale warning (naive linear projections only)
If all parameters and recording policies stayed unchanged, 274,924 seeds entail approximately 230,936,160,000 simulation rounds, 1.086 decimal TB of gzipped raw data, and a compressed-artifact equivalent near 465 GB. Linear extrapolation of this pilot's pipeline time is approximately 61.5 days of **one sequential runner**; this is *not* a measured Main runtime or a resource commitment. Large-scale runs require a new feasibility and precision decision. Do not silently weaken the locked `h=10`, switch metrics, or execute Main without explicit researcher reapproval.

## Outstanding audit/interpretation limits
- Pilot passed programmatic manifest integrity and independent payload SHA checks; per-round numeric interpretation, distributional assumptions and interval coverage are not fully independently validated by this audit.
- An independently derived finite-horizon DBR benchmark is still outstanding.
- Rolling profit is checkpoint-only; `greedy_stability` is based on exact sets of Q argmax actions including ties, separate from M1's epsilon-greedy distance.
- The artifact has a 14-day retention policy and needs durable archiving if required for the manuscript.
- The `N_required` estimator uses pilot sample SD with the locked 1.96 normal approximation and absolute precision `h=10`. Reporting significance after many contrasts needs the separate locked Holm procedure; this table is about sample precision, not hypothesis acceptance.
- Main 3B is **blocked pending a separate explicit decision** about the prohibitive N and research feasibility. No Main seeds 2001+ have been executed by this workflow.
