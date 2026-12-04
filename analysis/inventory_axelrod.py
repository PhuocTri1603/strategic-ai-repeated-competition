import csv
import inspect
import json
import math
from pathlib import Path
import axelrod as axl


CSV_COLUMNS = [
    "strategy_name",
    "strategy_origin",
    "source_module",
    "taxonomy_group",
    "library_version",
    "memory_depth",
    "stochastic",
    "adaptive",
    "payoff_dependent",
    "stationary",
    "makes_use_of",
    "dbr_eligible",
    "dbr_type",
    "information_eligible",
    "exclusion_reason",
    "verification_status",
    "raw_classifier",
]

BASELINE_SIX = [
    {
        "strategy_name": "Cooperator",
        "strategy_origin": "axelrod_library",
        "expected_dbr_type": "deterministic",
        "dbr_eligible": "true",
    },
    {
        "strategy_name": "Defector",
        "strategy_origin": "axelrod_library",
        "expected_dbr_type": "deterministic",
        "dbr_eligible": "true",
    },
    {
        "strategy_name": "TitForTat",
        "strategy_origin": "axelrod_library",
        "expected_dbr_type": "deterministic",
        "dbr_eligible": "true",
    },
    {
        "strategy_name": "WinStayLoseShift",
        "strategy_origin": "axelrod_library",
        "expected_dbr_type": "deterministic",
        "dbr_eligible": "true",
    },
    {
        "strategy_name": "GrimLikeMem1",
        "strategy_origin": "paper2_custom",
        "expected_dbr_type": "deterministic",
        "dbr_eligible": "true",
    },
    {
        "strategy_name": "QLearningMem1",
        "strategy_origin": "paper2_custom",
        "expected_dbr_type": "unsupported",
        "dbr_eligible": "false",
    },
]


def normalize_classifier_value(val):
    if isinstance(val, float) and math.isinf(val):
        return "inf"
    if isinstance(val, float) and math.isnan(val):
        return "nan"
    if isinstance(val, (set, tuple)):
        return sorted(list(val), key=lambda x: str(x))
    if isinstance(val, dict):
        return {str(k): normalize_classifier_value(v) for k, v in sorted(val.items(), key=lambda kv: str(kv[0]))}
    return val


def classify_axelrod_strategy(strategy_cls):
    clf = getattr(strategy_cls, "classifier", {}) or {}
    raw_clf_normalized = normalize_classifier_value(clf)
    raw_clf_json = json.dumps(raw_clf_normalized, ensure_ascii=False, sort_keys=True)

    mem_raw = clf.get("memory_depth", None)
    stochastic_raw = clf.get("stochastic", None)
    makes_use_of_raw = clf.get("makes_use_of", None)

    # Read source code safely for inspection (never conflating inspects_source with payoff dependence)
    try:
        src_text = inspect.getsource(strategy_cls)
    except Exception:
        src_text = ""

    # Memory depth normalization using math.isinf()
    mem_is_inf = False
    mem_int = None
    if isinstance(mem_raw, float) and math.isinf(mem_raw):
        mem_is_inf = True
        mem_str = "inf"
    elif isinstance(mem_raw, int) and not isinstance(mem_raw, bool):
        mem_int = mem_raw
        mem_str = str(mem_raw)
    elif mem_raw is None:
        mem_str = "unknown"
    else:
        mem_str = str(mem_raw)

    # Stochastic flag from classifier
    if isinstance(stochastic_raw, bool):
        stochastic_str = "true" if stochastic_raw else "false"
        is_stochastic = stochastic_raw
    else:
        stochastic_str = "unknown"
        is_stochastic = None

    # makes_use_of metadata
    if makes_use_of_raw is None:
        makes_use_of_str = "unknown"
    elif isinstance(makes_use_of_raw, (list, tuple, set)):
        makes_use_of_str = ";".join(str(x) for x in sorted(makes_use_of_raw, key=lambda v: str(v)))
    else:
        makes_use_of_str = str(makes_use_of_raw)

    # Adaptive internal state / learning update check from classifier & source mechanics (not name guessing)
    has_internal_learning_markers = any(
        token in src_text
        for token in (
            "self.q_table",
            "learning_rate",
            "discount_factor",
            "update(",
            "score_diff",
            "previous_yield",
        )
    )
    if has_internal_learning_markers:
        adaptive_str = "pending_review"
    elif mem_is_inf or (mem_int is not None and mem_int >= 0):
        adaptive_str = "pending_review"
    else:
        adaptive_str = "unknown"

    # Payoff dependence check via makes_use_of / source payoff references (not inspects_source)
    payoff_tokens = ("payoff", "R,", "S,", "T,", "P,", "CC", "CD", "DC", "DD")
    if "payoff" in makes_use_of_str.lower() or any(tok in src_text for tok in ("payoff_matrix", "R_payoff", "payoff")):
        payoff_dep_str = "pending_review"
    else:
        payoff_dep_str = "unknown"

    # Information eligibility under D3 (avoid name-only guesses; inspect classifier & special info flags)
    special_info_keys = ("manipulates_state", "manipulates_source", "inspects_source")
    if any(bool(clf.get(k, False)) for k in special_info_keys):
        info_elig_str = "pending_review"
    elif makes_use_of_raw is not None or mem_int is not None or mem_is_inf:
        info_elig_str = "pending_review"
    else:
        info_elig_str = "unknown"

    # Stationarity separated from memory depth (do not equate infinite memory with non-stationarity)
    if is_stochastic is not None and (mem_is_inf or mem_int is not None):
        stationary_str = "pending_review"
    else:
        stationary_str = "unknown"

    # Taxonomy group A-F (conservative; flag unverified cases for audit)
    if any(bool(clf.get(k, False)) for k in special_info_keys):
        group = "F"
        dbr_elig_str = "false"
        dbr_type = "unsupported"
        exclusion_reason = "Special/privileged interaction or source inspection flag in classifier; requires D3 audit"
    elif mem_is_inf:
        group = "D"
        dbr_elig_str = "false"
        dbr_type = "unsupported"
        exclusion_reason = "Infinite memory depth; exact 4-state stationary DBR not directly established"
    elif mem_int is not None and mem_int > 1:
        group = "D"
        dbr_elig_str = "false"
        dbr_type = "unsupported"
        exclusion_reason = f"Memory depth {mem_int} exceeds 4-state memory-1 DBR scope"
    elif mem_int == 0 and is_stochastic is False:
        group = "A"
        dbr_elig_str = "pending_review"
        dbr_type = "deterministic"
        exclusion_reason = ""
    elif mem_int == 1 and is_stochastic is False:
        group = "B"
        dbr_elig_str = "pending_review"
        dbr_type = "deterministic"
        exclusion_reason = ""
    elif (mem_int in (0, 1)) and is_stochastic is True:
        group = "C"
        dbr_elig_str = "pending_review"
        dbr_type = "stochastic"
        exclusion_reason = ""
    else:
        group = "pending_review"
        dbr_elig_str = "unknown"
        dbr_type = "unknown"
        exclusion_reason = "Classifier fields incomplete or require manual/source verification"

    return {
        "strategy_name": strategy_cls.__name__,
        "strategy_origin": "axelrod_library",
        "source_module": getattr(strategy_cls, "__module__", "unknown"),
        "taxonomy_group": group,
        "library_version": axl.__version__,
        "memory_depth": mem_str,
        "stochastic": stochastic_str,
        "adaptive": adaptive_str,
        "payoff_dependent": payoff_dep_str,
        "stationary": stationary_str,
        "makes_use_of": makes_use_of_str,
        "dbr_eligible": dbr_elig_str,
        "dbr_type": dbr_type,
        "information_eligible": info_elig_str,
        "exclusion_reason": exclusion_reason,
        "verification_status": "unverified_automated_stub",
        "raw_classifier": raw_clf_json,
    }


def custom_baseline_rows(lib_version):
    return [
        {
            "strategy_name": "GrimLikeMem1",
            "strategy_origin": "paper2_custom",
            "source_module": "paper2.custom_strategies.grim_like_mem1",
            "taxonomy_group": "B",
            "library_version": lib_version,
            "memory_depth": "1",
            "stochastic": "false",
            "adaptive": "false",
            "payoff_dependent": "false",
            "stationary": "true",
            "makes_use_of": "own_last_action;opponent_last_action",
            "dbr_eligible": "true",
            "dbr_type": "deterministic",
            "information_eligible": "true",
            "exclusion_reason": "",
            "verification_status": "verified_baseline_spec",
            "raw_classifier": json.dumps({"custom": True, "memory_depth": 1, "stochastic": False}, sort_keys=True),
        },
        {
            "strategy_name": "QLearningMem1",
            "strategy_origin": "paper2_custom",
            "source_module": "paper2.learning.q_learning_mem1",
            "taxonomy_group": "E",
            "library_version": lib_version,
            "memory_depth": "1",
            "stochastic": "true",
            "adaptive": "true",
            "payoff_dependent": "true",
            "stationary": "false",
            "makes_use_of": "own_last_action;opponent_last_action;own_realized_profit",
            "dbr_eligible": "false",
            "dbr_type": "unsupported",
            "information_eligible": "true",
            "exclusion_reason": "Adaptive learning policy updates non-stationarily during interaction (D4/D5)",
            "verification_status": "verified_baseline_spec",
            "raw_classifier": json.dumps({"custom": True, "memory_depth": 1, "adaptive": True}, sort_keys=True),
        },
    ]


def validate_inventory(rows):
    names = [r["strategy_name"] for r in rows]
    assert len(names) == len(set(names)), "Duplicate strategy_name found in inventory"

    name_set = set(names)
    for item in BASELINE_SIX:
        assert item["strategy_name"] in name_set, f"Missing baseline strategy: {item['strategy_name']}"

    versions = {r["library_version"] for r in rows}
    assert versions == {"4.14.0"}, f"Expected Axelrod version 4.14.0, found {versions}"


def main():
    assert axl.__version__ == "4.14.0", f"Expected axelrod==4.14.0, got {axl.__version__}"

    rows = [classify_axelrod_strategy(cls) for cls in axl.strategies]
    rows.extend(custom_baseline_rows(axl.__version__))
    rows.sort(key=lambda r: (r["taxonomy_group"], r["strategy_origin"], r["strategy_name"]))

    validate_inventory(rows)

    out_csv = Path("docs/AXELROD_STRATEGY_INVENTORY.csv")
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    out_audit = Path("docs/AXELROD_INVENTORY_AUDIT.md")
    group_counts = {}
    for r in rows:
        group_counts[r["taxonomy_group"]] = group_counts.get(r["taxonomy_group"], 0) + 1

    audit_lines = [
        "# Axelrod Strategy Inventory Audit",
        "",
        f"- **Library Version:** `axelrod=={axl.__version__}`",
        f"- **Total Inventoried Entries:** `{len(rows)}` (including `paper2_custom` baseline entries)",
        "- **Validation Status:** Passed uniqueness, baseline-6 presence, and version checks.",
        "",
        "## Group Counts",
        "",
        "| Taxonomy Group | Count |",
        "| --- | ---: |",
    ]
    for grp, cnt in sorted(group_counts.items(), key=lambda kv: kv[0]):
        audit_lines.append(f"| `{grp}` | {cnt} |")

    audit_lines.extend([
        "",
        "## Baseline Six Verification",
        "",
        "| Strategy | Origin | Expected DBR Type | Present |",
        "| --- | --- | --- | :---: |",
    ])
    present_names = {r["strategy_name"] for r in rows}
    for item in BASELINE_SIX:
        audit_lines.append(
            f"| `{item['strategy_name']}` | `{item['strategy_origin']}` | `{item['expected_dbr_type']}` | {'Yes' if item['strategy_name'] in present_names else 'No'} |"
        )

    out_audit.write_text("\n".join(audit_lines) + "\n", encoding="utf-8")
    print(f"Inventory written to {out_csv} ({len(rows)} rows) and audit to {out_audit}")


if __name__ == "__main__":
    main()

