from fractions import Fraction
import csv
import itertools
from pathlib import Path

STATES = [(0, 0), (0, 1), (1, 0), (1, 1)]
STATE_LABELS = ["CC", "CD", "DC", "DD"]
STATE_TO_IDX = {s: idx for idx, s in enumerate(STATES)}
POLICIES = list(itertools.product([0, 1], repeat=4))


def pol_str(p):
    return "".join("D" if a == 1 else "C" for a in p)


def payoff_i(a_i, a_j, m, B, d, F, H):
    q_i = Fraction(m + 2 * d * a_i - d * a_j, 3 * B)
    return H * B * (q_i ** 2) - F * a_i


def next_state_idx(a_i, a_j):
    return STATE_TO_IDX[(a_i, a_j)]


def solve_policy_value_exact(sigma_i, sigma_j, payoffs_map, gamma_val):
    """Exact solution of (I - gamma * M) V = u using Fraction Gaussian elimination."""
    n = 4
    aug = []
    for r in range(n):
        a_i = sigma_i[r]
        a_j = sigma_j[r]
        ns = next_state_idx(a_i, a_j)
        u_r = payoffs_map[(a_i, a_j)]
        row = [Fraction(0)] * n + [u_r]
        row[r] += Fraction(1)
        row[ns] -= gamma_val
        aug.append(row)

    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if pivot is None:
            raise ValueError("Singular system during exact policy evaluation")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        piv = aug[col][col]
        for c in range(col, n + 1):
            aug[col][c] /= piv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                factor = aug[r][col]
                for c in range(col, n + 1):
                    aug[r][c] -= factor * aug[col][c]

    return [aug[r][n] for r in range(n)]


def verify_bellman_optimality(V_opt, sigma_j, payoffs_map, gamma_val):
    for s_idx in range(4):
        a_j = sigma_j[s_idx]
        rhs_vals = [
            payoffs_map[(a_i, a_j)] + gamma_val * V_opt[next_state_idx(a_i, a_j)]
            for a_i in (0, 1)
        ]
        if V_opt[s_idx] != max(rhs_vals):
            return False
    return True


def main():
    m = Fraction(8)
    B = Fraction(1)
    d = Fraction(1)
    F = Fraction(10)
    gamma = Fraction(19, 20)  # 0.95

    dbr_records = {}
    for H_val in [3, 4]:
        H = Fraction(H_val)
        payoffs_map = {
            (a_i, a_j): payoff_i(a_i, a_j, m, B, d, F, H)
            for a_i in (0, 1) for a_j in (0, 1)
        }
        for sigma_j in POLICIES:
            best_V = [None] * 4
            opt_actions = [set() for _ in range(4)]
            evaluated = {}

            for sigma_i in POLICIES:
                V_vec = solve_policy_value_exact(sigma_i, sigma_j, payoffs_map, gamma)
                evaluated[sigma_i] = V_vec
                for s_idx in range(4):
                    if best_V[s_idx] is None or V_vec[s_idx] > best_V[s_idx]:
                        best_V[s_idx] = V_vec[s_idx]
                        opt_actions[s_idx] = {sigma_i[s_idx]}
                    elif V_vec[s_idx] == best_V[s_idx]:
                        opt_actions[s_idx].add(sigma_i[s_idx])

            assert verify_bellman_optimality(best_V, sigma_j, payoffs_map, gamma)
            global_policies = [p for p, v in evaluated.items() if v == best_V]
            assert global_policies
            assert all(opt_actions[k] == {p[k] for p in global_policies} for k in range(4))
            dbr_records[(H_val, sigma_j)] = {
                "V": best_V,
                "opt_actions": opt_actions,
                "global_policies": global_policies,
            }

    out_dir = Path("results/analytical")
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. dbr_values.csv (128 rows)
    val_rows = []
    for H_val in [3, 4]:
        for sigma_j in POLICIES:
            rec = dbr_records[(H_val, sigma_j)]
            for s_idx, s_lbl in enumerate(STATE_LABELS):
                v_exact = rec["V"][s_idx]
                acts = sorted(list(rec["opt_actions"][s_idx]))
                act_str = "/".join("D" if a == 1 else "C" for a in acts)
                val_rows.append({
                    "H": str(H_val),
                    "gamma": "0.95",
                    "opponent_policy": pol_str(sigma_j),
                    "initial_state": s_lbl,
                    "dbr_value_exact": str(v_exact),
                    "dbr_value_float6": f"{float(v_exact):.6f}",
                    "optimal_action_at_state": act_str,
                })

    with (out_dir / "dbr_values.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(val_rows[0].keys()))
        w.writeheader()
        w.writerows(val_rows)

    # 2. dbr_policies.csv (32 rows)
    pol_rows = []
    for H_val in [3, 4]:
        for sigma_j in POLICIES:
            rec = dbr_records[(H_val, sigma_j)]
            per_state_sets = [
                "/".join("D" if a == 1 else "C" for a in sorted(list(rec["opt_actions"][s_idx])))
                for s_idx in range(4)
            ]
            pol_rows.append({
                "H": str(H_val),
                "gamma": "0.95",
                "opponent_policy": pol_str(sigma_j),
                "opt_action_CC": per_state_sets[0],
                "opt_action_CD": per_state_sets[1],
                "opt_action_DC": per_state_sets[2],
                "opt_action_DD": per_state_sets[3],
                "representative_best_policy": pol_str(rec["global_policies"][0]),
                "all_global_optimal_policies": "/".join(map(pol_str, rec["global_policies"])),
                "V_CC_exact": str(rec["V"][0]),
                "V_CD_exact": str(rec["V"][1]),
                "V_DC_exact": str(rec["V"][2]),
                "V_DD_exact": str(rec["V"][3]),
            })

    with (out_dir / "dbr_policies.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(pol_rows[0].keys()))
        w.writeheader()
        w.writerows(pol_rows)

    # 3. dbr_policy_changes.csv (64 rows)
    chg_rows = []
    for sigma_j in POLICIES:
        rec3 = dbr_records[(3, sigma_j)]
        rec4 = dbr_records[(4, sigma_j)]
        for s_idx, s_lbl in enumerate(STATE_LABELS):
            a3_set = rec3["opt_actions"][s_idx]
            a4_set = rec4["opt_actions"][s_idx]
            a3_str = "/".join("D" if a == 1 else "C" for a in sorted(list(a3_set)))
            a4_str = "/".join("D" if a == 1 else "C" for a in sorted(list(a4_set)))
            chg_rows.append({
                "opponent_policy": pol_str(sigma_j),
                "initial_state": s_lbl,
                "opt_action_H3": a3_str,
                "opt_action_H4": a4_str,
                "action_changed": "true" if (a3_set != a4_set) else "false",
                "V_H3_float6": f"{float(rec3['V'][s_idx]):.6f}",
                "V_H4_float6": f"{float(rec4['V'][s_idx]):.6f}",
            })

    with (out_dir / "dbr_policy_changes.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(chg_rows[0].keys()))
        w.writeheader()
        w.writerows(chg_rows)

    print("DBR validation complete: 128 values, 32 policy profiles, 64 regime transitions.")


if __name__ == "__main__":
    main()

