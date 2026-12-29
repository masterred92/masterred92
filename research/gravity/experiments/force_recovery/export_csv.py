"""Rebuild the three published CSV tables from the two experiment outputs."""
import csv
import json
from pathlib import Path


def flatten(run):
    models = run["models"]
    validation = run["validation_observed_nrmse"]
    test = run["test_oracle_nrmse"]
    return {
        **{k: run[k] for k in ("law", "noise", "seed", "chosen")},
        "p": models["power"]["p"],
        "power_mu": models["power"]["mu"],
        "eps": models["softened"]["eps"],
        "softened_mu": models["softened"]["mu"],
        "validation_power": validation["power"],
        "validation_softened": validation["softened"],
        "test_power": test["power"],
        "test_softened": test["softened"],
        "test_fixed": test["fixed_inverse_square"],
        "test_constant": test["constant"],
        **{k: run[k] for k in ("nonpositive_fraction", "validation_tangential_fraction", "central_warning")},
    }


def write(name, rows):
    with open(name, "w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    primary = json.loads(Path("results.json").read_text(encoding="utf-8"))
    windows = json.loads(Path("window_results.json").read_text(encoding="utf-8"))
    write("results_summary.csv", primary["summary"])
    write("results_runs.csv", [flatten(row) for row in primary["runs"]])
    write("window_summary.csv", windows)
