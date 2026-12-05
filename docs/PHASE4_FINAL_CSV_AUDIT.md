# Phase 4 — Final CSV-to-manuscript numeric reconciliation
Date: 2026-12-05. This is a non-simulation read-only verification of **archived** Main 3B results. Main data release: https://github.com/PhuocTri1603/strategic-ai-repeated-competition/releases/tag/main3b-v1.0.0.

## Data provenance
- GitHub Actions Main run 47358306793; sha ff797ab891fa9fcc6800d7a50ec6226a643d1d0f; 30/30 jobs successful.
- Pooled source: archived artifact 15871279631, release pooled TAR SHA256 9147122f220d40b3d625c726829d648198db3a15dd0db17c5913e1c6fb7e4a6d.
- Figure generation run 47503595343 successfully re-downloaded and checked main3b-pooled.tar with sha256sum -c, generated 4 figure families (12 PDF/SVG/PNG files) and two **read-only aggregate audit CSVs** under docs/figures/ (commit 6e118f8b1f26bef6ec205a891c33f4bebe76712f).
- CSV source: docs/figures/audit_statistics.csv, derived from statistics.csv.gz; and docs/figures/audit_mechanisms.csv, derived by grouping original metrics.csv.gz and diagnostics.csv.gz, and merging original survival.csv.gz and event censor rates. These contain means, uncertainties and diagnostics for all six opponents and the A1/A2 cells at K1000.
- The figure artifact ZIP 15925209206 has SHA256 9c929c32418a8acbbdee77efdb0cd5e356a5f87113fa2a420cc3ab61fb39757d; locally downloaded, exact ZIP digest matched and CRC test passed. All 14 entries listed and 4 PNGs opened visually.
## Numeric reconciliation
Numbers were compared **programmatically** against the actual Markdown table cells rather than by transcribing previously reported values. Tolerances reflect publication rounding; the comparison does not substitute for engine-level replay.

| Manuscript | Compared values | Source | Result |
|---|---:|---|---|
| Table 1: analytical quantities and stationary DBR | 12 analytical stage payoffs/thresholds and six opponent-specific DBR cases (as defined by frozen Phase 1) | Phase 1 locked specification and DBR enumerator, not simulation CSV | Retained, subject to proofreading in typeset manuscript |
| Table 2: 12 primary ERE results | 60 | statistics.csv.gz via audit_statistics; mean S3 profit via audit_mechanisms | 60/60 within rounding |
| Table 3: 18 secondary contrasts | 90 | statistics.csv.gz via audit_statistics; mean, t-CI, bootstrap CI for every cell | 89/90 matched at first pass. Corrected **Q-learning, C_asym, bootstrap upper bound**: 948.42 printed vs 949.418443 archive, now **949.42**. All 18 Holm p thresholds were independently checked against archive and matched. |
| Table 4a: M1, stability, M3 (TLR), suitability | 78 | metrics.csv.gz and diagnostics.csv.gz via audit_mechanisms | 78/78 within rounding |
| Table 4b: direct/adaptation decomposition | 36 | metrics.csv.gz via audit_mechanisms | 36/36 within rounding |
| Table 4c: RMST/censor | 48 | survival.csv.gz and events.csv.gz via audit_mechanisms | 48/48 within rounding |

**Total mechanically checked in initial pass:** 264 numeric values in Tables 2, 3, 4a and 4b; **263** matched directly, **1** corrected. In addition 48 Table 4c values matched (312 cells assessed overall). The 12 Holm family thresholds and 6 directional family thresholds also met their reported significance conditions; the archive's 66/66 statistical audit was previously documented. No numerical anomaly was found in Table 4c. The wrong bootstrap upper bound affected only reporting and did not change point estimates, CI sign, or qualitative inference.

## Visual inspection
- Figure 1 primary ERE: readable, no clipped labels, payoff-unit axis and t-CI caption.
- Figure 2 technology-adjusted contrasts: readable, signs and x-axis sensible.
- Figure 3 policy distance versus ERE: observed two collisions around AllD/Grim-like in both scenarios. **Fixed and visually rechecked.** Initial annotations collided. Final Figure 3 uses separate A1/A2 facets and consistent six-opponent legend; no clipped text or label overlap.
- Figure 4 RMST and censoring: 2-by-2 layout readable with separate A1/A2 and S1/S3 encodings. RMST panels explicitly label marginal group CIs; censoring panels use percentage. Large right-censor values correspond to Q-learning and TFT/WSLS as archived.
- No claim was made of an independent paired RMST inferential test, and no new simulation was run.

## Bibliographic metadata review
- Nowak, Sigmund and El-Sedy (1995), *Automata, repeated games and noise*, Journal of Mathematical Biology **33:703–722**, DOI **10.1007/BF00184645**; journal PDF/index metadata checked; content-level verification remains indirect.
- Posch (1999), *Win–Stay, Lose–Shift Strategies for Repeated Games—Memory Length, Aspiration Levels and Noise*, Journal of Theoretical Biology **198(2):183–195**, DOI **10.1006/jtbi.1999.0909**; publisher/index verified.
- Tsang and Zahra (2008), *Organizational unlearning*, Human Relations **61(10):1435–1462**, DOI **10.1177/0018726708095710**; publisher verified.
- The other ten references were retained from the Phase 1 register, not newly full-text-verified in this final numerical audit. Preserve verification-depth distinction (originally 11 abstract/metadata/excerpt; two indirect content references). Bibliographic completion is not an exhaustive novelty search.

## Disclosure
The reference source contains a small h precision miss for WSLS A1: 100.2136 rather than 100 (0.21% difference), N=2750 fixed. H3 parameter sensitivity remains untested. RMST comparisons S1/S3 are descriptive. Figure-generation workflow only reads archived pooled data and does not call the simulation engine. The corrected Figure 3 workflow run 47504261057 completed SUCCESS. Final figure commit b7ab53598eab6e608ed29cd0dbc714754662bc14 saved all four figure families to docs/figures. Artifact 15926077898 ZIP SHA256 bdd8f846da12e35b922e2092a4c021af40a2722207ed5f3808e011098a0f3025; downloaded locally, hash verified and all 14 ZIP entries passed CRC. The final Figure 3 PNG was opened and inspected: legend and plot labels are now readable. **Researcher sign-off to close Phase 4 remains pending.**
