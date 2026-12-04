# Main 3B — activation after Technical Readiness PASS

Approved execution request: Paper 2 Main 3B, 2,750 independent seeds (2001–4750), fixed D1–D7, D8.1–D8.9 with D8.6 h=100, frozen Phase 2 engine and frozen M1–M4, four Holm families.

The researcher explicitly instructed activation after Readiness PASS. Readiness run 47356694114, job 145123013870 completed success: technical seeds 1–10 only; recovery 360 trajectories per five-seed chunk with zero resimulation, pooled eight tables identical to unsplit, synthetic N2750 resource probe and Release SHA256 readback PASS.

Activate one Main run from this commit only. Workflow gate requires exact push commit message and this document path; this document is not itself a result. Main outputs must be checked via GitHub Actions and final GitHub Release.

Execution: 27 chunks of 100 seeds, final 50 seeds; maximum four concurrent; 275 ten-seed raw TAR archives, SHA256, one pooled 2750-seed statistical analysis. All chunks and their checksums will be archived in GitHub Release main3b-v1.0.0. No automatic execution on subsequent ordinary pushes.
