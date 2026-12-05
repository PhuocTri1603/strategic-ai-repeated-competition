# Paper 2 — Publication source package

Title: Valuable Inertia: Strategic Learning and Technological Regime Shifts in Repeated Cournot Competition.

Canonical manuscript: [Markdown](PAPER2_MANUSCRIPT_DRAFT.md), editorial commit 3f93300a9a0d0a053364cd6017afb09bfd3b91b9. This is a journal-neutral source package, not a typeset PDF or an externally submitted manuscript.

## Package manifest
- PAPER2_MANUSCRIPT_DRAFT.md (six tables, four captions, Appendix A, references)
- figures/figure1_ere.{pdf,svg,png}
- figures/figure2_controls.{pdf,svg,png}
- figures/figure3_inertia.{pdf,svg,png}
- figures/figure4_rmst.{pdf,svg,png}
- PHASE4_FINAL_CSV_AUDIT.md
- PHASE4_APPROVAL.md
- PAPER2_PUBLICATION_PACKAGE.md (this file)

## Reproducibility statement
Pilot archive: https://github.com/PhuocTri1603/strategic-ai-repeated-competition/releases/tag/pilot-3a-v1.0.0
Main archive: https://github.com/PhuocTri1603/strategic-ai-repeated-competition/releases/tag/main3b-v1.0.0
Main simulation source: ff797ab891fa9fcc6800d7a50ec6226a643d1d0f; run 47358306793. Figures are derived from archived pooled summaries by .github/workflows/paper2-figures.yml, not new simulations. Figure commit b7ab53598eab6e608ed29cd0dbc714754662bc14. The Phase 4 reconciliation report records the scope of numerical checks; no fresh independent raw replay is claimed.

## Packaging
From a checkout at the publication commit, run the following from repository root (no simulation):
```sh
mkdir -p /tmp/paper2-publication/figures
cp docs/PAPER2_MANUSCRIPT_DRAFT.md docs/PHASE4_FINAL_CSV_AUDIT.md docs/PHASE4_APPROVAL.md docs/PAPER2_PUBLICATION_PACKAGE.md /tmp/paper2-publication/
cp docs/figures/figure{1_ere,2_controls,3_inertia,4_rmst}.{pdf,svg,png} /tmp/paper2-publication/figures/
(cd /tmp/paper2-publication && sha256sum *.md figures/* > SHA256SUMS && zip -r ../paper2-publication.zip .)
```

## Before external submission
Confirm author names/order, affiliations, corresponding author, ORCID, disclosures, acknowledgments, target venue, and license. Prepare venue-specific typeset PDF and check pagination, equations, references and figures. Reference verification depth remains as documented in the manuscript; metadata/full-text checks are not newly performed by this editorial step. No DOI or submission identifier is assigned here. Phase 5 remains open.
