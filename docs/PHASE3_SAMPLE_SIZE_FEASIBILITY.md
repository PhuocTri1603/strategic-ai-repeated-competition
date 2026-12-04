# Pilot 3A sample size feasibility — 2026-12-04
Main 3B remains locked. No change to D1–D7, D8.1–D8.9 or Phase 2 engine. Source: actual local ZIP artifact 15850336711, SHA256 042fe1b02b92f909c9a0e856ee2d8bb7b46ce3c68de91697029ef46f5ad33f14 independently recomputed. Read summary TAR CSVs; sample SD and means recomputed from 100 paired contrasts at K=1000. CIs and Holm p transcribed from statistics table, not independently recomputed in this pass. M2 from events and survival. Prior full shard audit reported in pilot validation; no independent replay of 84m rounds.

## Sensitivity (unfloored N)
|Opponent|Scenario|SD|10|25|50|100|250|
|---|---|---:|---:|---:|---:|---:|---:|
|AllC|A1|1848.7887|131307|21010|5253|1314|211|
|AllC|A2|639.5183|15712|2514|629|158|26|
|AllD|A1|1342.3489|69222|11076|2769|693|111|
|AllD|A2|215.4838|1784|286|72|18|3|
|TFT|A1|682.5495|17898|2864|716|179|29|
|TFT|A2|1236.6975|58755|9401|2351|588|95|
|WSLS|A1|2675.1630|274924|43988|10997|2750|440|
|WSLS|A2|1638.9144|103187|16510|4128|1032|166|
|Grim-like|A1|1342.3489|69222|11076|2769|693|111|
|Grim-like|A2|207.1003|1648|264|66|17|3|
|Q-learning|A1|2140.2997|175980|28157|7040|1760|282|
|Q-learning|A2|789.4765|23944|3831|958|240|39|

Floored maxima: 274924, 43988, 10997, 2750, 1000. F=10 per adoption decision; h is cumulative profit half-width, not per-round fee. At K=1000 these are 0.01,0.025,0.05,0.1,0.25 profit per round. No alternative h approved.

## Primary pilot signals (unadjusted 95% t and bootstrap intervals; Holm p)
|Opponent|Scenario|ERE mean|t CI|Bootstrap CI|Holm p|Mean/SD|S1 profit mean (SD)|S3 profit mean (SD)|ERE / S3 mean %|
|---|---|---:|---|---|---:|---:|---|---|---:|
|AllC|A1|3117.4800|2750.64, 3484.32|2755.66, 3483.38|8.756e-30|1.6862|34297.44 (29.76)|31179.96 (1850.04)|9.9983|
|AllC|A2|288.2800|161.39, 415.17|162.9, 415.32|0.000125964|0.4508|22533.45 (105.3)|22245.17 (616.68)|1.2959|
|AllD|A1|2133.9533|1867.6, 2400.3|1873.02, 2397.93|5.777e-28|1.5897|25836.73 (344.9)|23702.77 (1301.88)|9.0030|
|AllD|A2|81.9200|39.16, 124.68|39.68, 124.29|0.000519044|0.3802|16716.82 (38.38)|16634.9 (207.45)|0.4925|
|TFT|A1|477.0000|341.57, 612.43|349.32, 614.41|2.943e-9|0.6989|28251.05 (222.93)|27774.05 (649.31)|1.7174|
|TFT|A2|50.1700|-195.22, 295.56|-182.78, 298.91|0.6858552|0.0406|19862.62 (343.08)|19812.45 (1221.13)|0.2532|
|WSLS|A1|1844.4867|1313.68, 2375.3|1334.25, 2382.41|4.086e-9|0.6895|28799.8 (673.67)|26955.31 (2499.56)|6.8428|
|WSLS|A2|686.9067|361.71, 1012.1|367.68, 1010.75|0.000348198|0.4191|19950.58 (153.39)|19263.68 (1617.03)|3.5658|
|Grim-like|A1|2133.9533|1867.6, 2400.3|1873.02, 2397.93|5.777e-28|1.5897|25836.73 (344.9)|23702.77 (1301.88)|9.0030|
|Grim-like|A2|82.5000|41.41, 123.59|42.14, 123.39|0.000519044|0.3984|16717.4 (38.19)|16634.9 (207.45)|0.4959|
|Q-learning|A1|841.6711|416.99, 1266.35|424.87, 1248.12|0.000519044|0.3932|27777.19 (2532.39)|26935.52 (2510.17)|3.1248|
|Q-learning|A2|331.7267|175.08, 488.38|177.25, 486.8|0.000348198|0.4202|19305.99 (564.05)|18974.26 (947.17)|1.7483|

All 12 positive point estimates, 11 Holm p<0.05; TFT A2 inconclusive. This is exploratory pilot, not confirmation. Positive mean does not rule out negative individual transfer or negative shock-specific contrast C_up/C_down. High variance is not necessarily small effect. Identical AllD and Grim-like A1 results warrant checking realized histories before treating as independent evidence.

## M2 restricted mean adaptation time (rounds) and censored counts /100
|Opponent|Scenario|S1 RMST|S3 RMST|S1 censored|S3 censored|
|---|---|---:|---:|---:|---:|
|AllC|A1|600|4490|0|0|
|AllC|A2|600|1512|0|0|
|AllD|A1|720|4532|0|0|
|AllD|A2|600|600|0|0|
|TFT|A1|600|1012|0|0|
|TFT|A2|2504|4238|0|16|
|WSLS|A1|1022|3696|0|6|
|WSLS|A2|2214|4356|0|15|
|Grim-like|A1|720|4532|0|0|
|Grim-like|A2|600|600|0|0|
|Q-learning|A1|4904|4336|12|17|
|Q-learning|A2|1252|2858|3|7|

RMST horizon 10000; lower is faster relative to S4 target, not proof of optimality. S1 faster in nine cells, tied in two, slower in Q-learning A1. No paired RMST difference significance test claimed. At h=100 max N=2750, at h=250 floor N=1000; consider economic materiality before any protocol amendment. Main remains unapproved.

## Preservation
Original ZIP verified in working runtime; durable project archive not yet confirmed. Artifact expires 2026-12-18. Independent finite-horizon DBR oracle remains open; rolling profit checkpoint-only. Do not treat temporary runtime copy as permanent archive.
