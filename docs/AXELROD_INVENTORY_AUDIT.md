# Axelrod Strategy Inventory Audit

- **Library Version:** `axelrod==4.14.0`
- **Total Inventoried Entries:** `245` (including `paper2_custom` baseline entries)
- **Validation Status:** Passed uniqueness, baseline-6 presence, and version checks.

## Group Counts

| Taxonomy Group | Count |
| --- | ---: |
| `A` | 2 |
| `B` | 9 |
| `C` | 26 |
| `D` | 207 |
| `E` | 1 |

## Baseline Six Verification

| Strategy | Origin | Expected DBR Type | Present |
| --- | --- | --- | :---: |
| `Cooperator` | `axelrod_library` | `deterministic` | Yes |
| `Defector` | `axelrod_library` | `deterministic` | Yes |
| `TitForTat` | `axelrod_library` | `deterministic` | Yes |
| `WinStayLoseShift` | `axelrod_library` | `deterministic` | Yes |
| `GrimLikeMem1` | `paper2_custom` | `deterministic` | Yes |
| `QLearningMem1` | `paper2_custom` | `unsupported` | Yes |
