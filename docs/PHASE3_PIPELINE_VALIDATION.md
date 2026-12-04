# Phase 3 pipeline — technical run audit (2026-12-04)

Status: observed CI PASS for technical-only data pipeline; **not yet approved for Pilot 3A**. Source commit a1dca1d344f14b32518be34a66f03f07f0f4a151. Run https://github.com/PhuocTri1603/strategic-ai-repeated-competition/actions/runs/47319091445 job 144993617958.

## Verified from GitHub Actions job log
- Completed SUCCESS, CPython 3.12.16, NumPy 2.4.6, SciPy 1.17.1.
- `unittest discover`: 14 tests, all PASS, 2.127 seconds. Includes Phase 1 DBR cross-check, metrics formula unit checks and manifest corruption/duplicate checks.
- `python -m src.phase3_pipeline results/phase3/technical/47319091445`: `{"status":"PASS","seconds":80.214543379,"bytes":39163824,"shards":1446,"blocks":240,"rounds":8400000}`.
- Artifact ID 15832116822, name `phase3-technical`, 16,893,883 bytes, SHA256 f3406f86a43116dd3621d7658b4db4031c148d193e6c0f4f2613524fbd3d9e5d, expires 2026-12-18 10:48:17 UTC.
- Deprecation warnings remain in `actions/upload-artifact@v4`: Node.js 20 forced to Node 24, `punycode`, `url.parse()`. No observed test failure. Git branch-name init hint is informational.

## Scale only (not a performance guarantee)
Technical output 39.163824 decimal MB for 10 seeds = approximately 391.64 MB for 100 or 3.916 GB for 1000 at identical file layout and compression characteristics; upload ZIP 16.893883 MB for 10 seeds corresponds to 168.94 MB and 1.689 GB respectively. Pipeline time 80.21 sec implies idealized linear 802 sec pilot, 8021 sec main; excludes potential platform limits, artifact overhead, concurrency, queuing, bootstrap scaling, and storage costs. **No pilot or main run performed.** Shard count scales roughly 14,460 (pilot) and 144,600 (main), demanding batching.

## Checks to complete before authorization
1. Audit the output artifact's data content, manifest row-count expectations, identity and resume—not solely its successful upload. Existing manifest `expected_rows` is set from observed rows; this does not detect truncated but internally consistent files. Resume currently recomputes trajectories then compares existing shards.
2. Audit metric implementation carefully, particularly nonstationary Q opponent, S4 integration and event-window accuracy, and add independent golden-case tests; current tests establish only their stated cases, not universal numerical validity.
3. Implement bootstrap of independently resampled S4 reference and adaptation-lag events, RMST uncertainty, rolling-profit and statewise M1 summaries if required before pilot.
4. Review per-round output layout against D8.1 checkpoint-only Q storage. Verify no Q is stored each round and all snapshots required are present.
5. Resolve or explicitly accept remaining upload-artifact deprecation warnings and document storage/retention plan. Technical artifact expires after 14 days.
6. Researcher approval is required before pilot 100 seeds; Phase 3 main experiment is separately gated. D1–D7 and Phase 2 engine unchanged.

## Upgrade evidence — pending CI
Researcher approved batches of ten seeds. Commits e4be9a1acdeb437ed9acb9bb43cb7066b49d5625 (independent counts and paired-shard recovery), 012a6b4e637572d6cc778c28e3e9695a7cb13d27 (S4 independent bootstrap, RMST percentile bounds, secondary metric bounds, checkpoint diagnostics), 9256c7a37032fbd98339af7adb557d0d4e4b5ebe (technical batch tar and SHA256SUMS, upload-artifact v6), abfa4a714656ccb4b34e9f8732a40079c0a8ef51 (additional tests). CI results not yet retrieved. Technical-only batch packaging; no pilot/main execution. Recovery requires both trajectory and checkpoint shard; S4 final state not restored for 20000-round reference because only its trace is consumed. Diagnostics at approved horizons only; rolling profit is trailing up to 200 rounds at checkpoints. Independent finite DBR reference and dedicated recovery replay test remain open. No claim of warning resolution or new PASS until logs verified.


## Verified updated technical CI — run 47320212499
- Actual workflow run https://github.com/PhuocTri1603/strategic-ai-repeated-competition/actions/runs/47320212499, job 144997475743, tested commit abfa4a714656ccb4b34e9f8732a40079c0a8ef51: **completed SUCCESS**.
- CPython 3.12.16, NumPy 2.4.6, SciPy 1.17.1. `python -m unittest discover -s tests -v`: **16/16 PASS** in 2.934 seconds, including extra unit tests for reference bootstrap and independent expected row counts. Phase 1 DBR reference check printed PASS for 128 infinite values, 32 profiles and 512 finite bounds.
- Pipeline printed `{"status":"PASS","seconds":110.17642710999999,"bytes":39203248,"shards":1448,"blocks":240,"rounds":8400000}`. Raw output size 39,203,248 bytes; 1,448 shards; 8,400,000 interactions. This is a technical run only on seeds 1–10.
- `Package technical batch 1-10`: PASS, containing `seeds-0001-0010.tar` and `SHA256SUMS`. `actions/upload-artifact@v6`: PASS. Artifact ID 15832467829, size 16,569,007 bytes, digest `sha256:1bed47c62a93521e9fcbe360f0295b949027a560b2a5aedf4db9315a261d74fa`, expires 2026-12-18. No Node20/punycode/url.parse warnings observed in this job; informational Git init.defaultBranch hint persists.
- Relative to prior run 47319091445 (14 tests, 80.2145 sec, 39,163,824 bytes, 1,446 shards), pipeline runtime increased and two diagnostic files were added. Not a controlled hardware benchmark.
- **Remaining scientific/engineering limits:** CI confirms these cases execute but does not independently verify every output calculation. No end-to-end second-run recovery timing/invariance test or new independently derived finite-horizon DBR reference is documented. The `greedy_stability` exported currently compares epsilon-greedy action probabilities exactly (not just greedy action sets); label should be reviewed. The S4 resampling implementation and event recomputation pass toy tests but need artifact-level audit of confidence interval semantics before publication. Batch TAR SHA256 is generated but the CI log does not show independent extraction/reverification of every nested shard in the new batch. Keep Pilot 3A and Main 3B gated by explicit researcher approval; no pilot/main execution occurred in this run.
