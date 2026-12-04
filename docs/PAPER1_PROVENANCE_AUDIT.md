# Paper 1 provenance audit — 2026-12-04

Status: local archive integrity, historical engine identity and selected uploaded manuscript results verified; remote Zenodo/SSRN byte identity pending. D1–D7 unchanged; Phase 2 closed.

## Evidence
- User-supplied axelrod-cournot-zenodo-licensed-release.zip SHA256 0c199daf3f0cd14f64d8d8b40b514305d1e60f115d43d842204fd760f7cfc0e1. All 282 entries in manifest_licensed_release.json match size and SHA256; all 10 nested data ZIPs pass CRC.
- Uploaded Axelrod_Cournot_Manuscript(2).pdf (28 pages) SHA256 6ff3652178506ae7aa96c48d98a9b04c3edd6abd2f23a924c6f38cadae0fafc8. Archived paper/manuscript.pdf (28 pages) SHA256 80403e77422a1436eb1f524a74802a09f30b8eb763ac68ca36d0477b9dc4d9ea. Distinct PDF builds; selected substantive results agree, not byte-identical. Uploaded PDF cites DOI 10.5281/zenodo.24419650 v1.0.0. Remote deposited ZIP and SSRN PDF not independently retrieved.
- Paper 1 repository PhuocTri1603/firm-learning-under-technological-heterogeneity. Tournament commit 10e156af4454a9d72d6644c543563105ace9e5bb, experiments/axelrod_cournot_allc_alld_control17.py; GitHub blob 1ba94c6e2b92f5dd4050ac37bb6f4d9b533ad90b matches git hash-object of archived simulation snapshot. Pairwise commit 1aed4e76211d6327d953f848640f2c3c255513d8, experiments/axelrod_cournot_pairwise_mechanism.py; GitHub blob 0fb7adcde10e3ca52285f0eb8cc5747ed0b0b40f matches archived release snapshot file. Release commit 7f61271e3c622513dde7b7af48c2e1187770589c is distinct.
- Tournament archive data/tournament_17_H3_H4_H5.zip SHA256 d3d557e00402a21f7dc975622598e36db8167b984a2e153b51a3ebbd5c9bf885; seed_strategy_scores_17.csv. 17 strategies, seeds 1001–1030, 5 repetitions, 200 turns, H=3,4,5 (primary manuscript H=3,4), m=8,d=1,F=10, Axelrod 4.14.0, NumPy 2.4.6. Normalized scores exclude self-play.
- Pairwise data/pairwise_H1_H6.zip SHA256 d1f4473cac8017ea27f615aec249abbb2a671ac5f1034ab89cf47a84e4cef3b7; pairwise_h1.csv through pairwise_h6.csv, 4080 rows each, no duplicate seed/i/j keys. Independent RNG, not tournament trajectories.
- Matched history ZIP SHA256 061409460d415d291587261dc487336da77fe0530c88ecf967b942ea99918561; reference sensitivity ZIP SHA256 0b05c8744dd1a30043e49aeb8c26a9b96868162dba3a2a14b60c6d614b3fa0d6. PDF Appendix A identifies pairwise run 44503437520 artifact 14519093893, matched-history run 44696583505 and reference run 44700795206; run/artifact server lineage not independently rechecked here.

## Economic consistency
Both historical engines and uploaded PDF Table 2.1 implement R=Hm²/9, S=H(m-d)²/9, T=H(m+2d)²/9-F, P=H(m+d)²/9-F. H3 R,S,T,P=64/3,49/3,70/3,17; H4=256/9,196/9,310/9,26. Earlier recorded H4 P=25.444444 and S=21.222222 are unsupported by these sources; origin unknown. Strict PD H in (45/16,90/17); joint auxiliary 2R>T+S interval (45/16,30/7). No D2 revision.

## Independent local checks
Tournament H3/H4 510 rows each; Nydegger means 20.5776652778 / 26.9851370370, Downing 19.6962854167 / 28.4198662037; gaps +0.8813798611 / -1.4347291667. Winners Nydegger 30/30 H3, Downing 28/30 and Defector 2/30 H4. Matches PDF Table 4.1.
Pairwise H3/H4 AI shares Nydegger .0244708333/.0044479167, Downing .488275/.7342604167; matches Table 4.2. Six-horizon all-opponent gaps .1622173611,.4625027778,.8736097222,-1.4164546296,-3.9566180556,-7.0376763889 match Table 4.11. Table 4.5 H4 -1.4164 differs from standard rounding -1.4165; archive audit accepts absolute error 0.0000546296 under approved 0.0001 tolerance. Preserve distinction.
Executed archive tools/full_axelrod_audit.py on reconstructed temporary archive: STATUS PASS CHECKS 182 PASSED 182 FAILED 0. Script carries forward prior audit cells, so not 182 wholly new independent calculations. Original simulation not rerun; no clean environment or exact bootstrap replay newly performed. Figure source identified but no new figure pixel comparison. Standalone verify_archive.py expects absent manifest.json; used direct manifest_licensed_release.json verification instead. No archive modifications.

## Gate
Local source and selected numeric provenance sufficient to confirm D2 baseline. Remote byte identity and original run/artifact linkage remain open; no claim of full independent simulation replication. Do not close Phase 1 until remaining DBR/literature documentation and explicit approval; do not start Phase 2.
