"""Analyze matched community pilot trials locally; no external services."""
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

MODES = ("manual", "assisted")
REQUIRED = ("pair_id", "mode_manual_or_assisted", "scenario_code", "order",
            "minutes_including_review", "first_pass_score_0_to_10",
            "final_score_0_to_10", "correction_count", "release_approved_yes_no",
            "independent_yes_no", "adverse_event_yes_no", "notes_redacted")


def number(value, field, maximum, integer=False):
    try:
        n = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Invalid {field}") from exc
    if not math.isfinite(n) or not 0 <= n <= maximum or (integer and not n.is_integer()):
        raise ValueError(f"Invalid {field}")
    return int(n) if integer else n


def flag(value, field):
    if value not in ("yes", "no"):
        raise ValueError(f"{field} must be yes or no")
    return value == "yes"


def analyze_trials(rows):
    pairs = defaultdict(dict)
    for row in rows:
        if any(key not in row or row[key] is None for key in REQUIRED):
            raise ValueError("Missing required pilot column or value")
        pair = row["pair_id"].strip()
        scenario = row["scenario_code"].strip()
        mode = row["mode_manual_or_assisted"].strip().lower()
        if not pair or not scenario or mode not in MODES:
            raise ValueError("Pair, scenario and valid mode are required")
        if mode in pairs[pair]:
            raise ValueError("Duplicate mode within a pair")
        order = number(row["order"], "order", 2, True)
        if order not in (1, 2):
            raise ValueError("Order must be 1 or 2 within each pair")
        pairs[pair][mode] = {
            "order": order, "scenario": scenario,
            "minutes": number(row["minutes_including_review"], "minutes", 1e8),
            "first": number(row["first_pass_score_0_to_10"], "first-pass score", 10, True),
            "final": number(row["final_score_0_to_10"], "final score", 10, True),
            "corrections": number(row["correction_count"], "correction count", 1e8, True),
            "approved": flag(row["release_approved_yes_no"], "approval"),
            "independent": flag(row["independent_yes_no"], "independence"),
            "adverse": flag(row["adverse_event_yes_no"], "adverse event"),
        }
    if not pairs:
        raise ValueError("No pilot trials supplied")
    for pair in pairs.values():
        if set(pair) != set(MODES):
            raise ValueError("Each pair requires one manual and one assisted trial")
        if {pair[m]["order"] for m in MODES} != {1, 2}:
            raise ValueError("Each pair requires distinct trial order")
        if pair["manual"]["scenario"] != pair["assisted"]["scenario"]:
            raise ValueError("Matched trials require the same scenario code")
    n = len(pairs)
    result = {"matched_pairs": n, "modes": {}}
    for mode in MODES:
        trials = [p[mode] for p in pairs.values()]
        result["modes"][mode] = {
            "total_minutes": sum(t["minutes"] for t in trials),
            "mean_first_pass_quality": sum(t["first"] for t in trials) / n,
            "mean_final_quality": sum(t["final"] for t in trials) / n,
            "total_corrections": sum(t["corrections"] for t in trials),
            "approval_rate_percent": 100 * sum(t["approved"] for t in trials) / n,
            "independent_trial_rate_percent": 100 * sum(t["independent"] for t in trials) / n,
            "adverse_events_flagged": sum(t["adverse"] for t in trials),
        }
    manual, assisted = (result["modes"][m] for m in MODES)
    before, after = manual["total_minutes"], assisted["total_minutes"]
    saved = before - after
    percent = saved / before * 100 if before else None
    if percent is not None and not math.isfinite(percent):
        raise ValueError("Time reduction exceeds supported numeric range")
    result.update(net_minutes_saved=saved, time_reduction_percent=percent,
                  assisted_slower_pairs=sum(p["assisted"]["minutes"] > p["manual"]["minutes"] for p in pairs.values()),
                  any_adverse_event=any(p[m]["adverse"] for p in pairs.values() for m in MODES))
    return result


def analyze_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        if len(fields) != len(set(fields)) or not set(REQUIRED).issubset(fields):
            raise ValueError("Invalid or incomplete pilot CSV header")
        return analyze_trials(reader)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(analyze_csv(args.csv), indent=2, allow_nan=False))
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(2, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
