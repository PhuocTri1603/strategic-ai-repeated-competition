# Phase 1 analytical validation — partial pass

Independent local execution of `analysis/validate_memory1.py` used exact rational arithmetic and deterministic path/cycle valuation. At each H, all 256 ordered pure memory-one policy pairs and all 2,048 unilateral deviation inequalities were checked. State order CC, CD, DC, DD; 0=C, 1=D.

| H | Equilibrium pairs | T | R | P | S |
|---|---|---|---|---|---|
| 3 | symmetric WSLS, Grim-like, AllD | 70/3 | 64/3 | 17 | 49/3 |
| 4 | symmetric Grim-like, AllD | 310/9 | 256/9 | 26 | 196/9 |

Minimum exact deviation margins at H=3: WSLS 127/60, Grim-like and AllD 2/3. At H=4: Grim-like and AllD 38/9. All assertions passed. No mixed-policy enumeration claimed.

WSLS gamma thresholds: 6/13 and 27/11. Grim-like: 6/19 and 27/38. H thresholds: 3510/1043 and 1800/359. Strict PD H interval: (2.812500, 5.294118), rounded display.

Remaining gates: independent DBR validation; direct reconciliation of Paper 1 manuscript and engine H=4 payoff; Axelrod version/eligibility; literature novelty; remaining operational conventions. No simulation engine implemented. This report supplements the frozen specification and does not amend the economic model.
