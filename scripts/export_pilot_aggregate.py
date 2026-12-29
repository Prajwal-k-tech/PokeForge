"""Export the locked exploratory pilot's non-identifying aggregate."""
import argparse
import hashlib
import json
import math
from pathlib import Path

EXPECTED = "06a3ba044988a8ce025d8a3c0e15f980da62623b5394ef7d7bd69b9925509526"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    raw = args.summary.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise SystemExit("Source summary hash mismatch")
    data = json.loads(raw)
    n = len(data["games"])
    wins = data["foulplay_wins"]
    if n != 10 or wins + data["metamon_wins"] != n:
        raise SystemExit("Unexpected pilot counts")
    z = 1.959963984540054
    p = wins / n
    denom = 1 + z*z/n
    center = (p + z*z/(2*n))/denom
    margin = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/denom
    result = {
        "schema_version": 1, "classification": "exploratory",
        "source_summary_sha256": EXPECTED, "games": n,
        "foulplay_wins": wins, "metamon_wins": data["metamon_wins"],
        "metamon_invalid_selections": data["metamon_invalid_selections"],
        "foulplay_wilson_95": [round(center-margin, 6), round(center+margin, 6)],
        "interval_caveat": "Descriptive binomial interval; games are paired and observations are not established independent.",
        "limitations": ["Two segments with overlapping host/server use during continuation; timing not isolated.",
                        "One Metamon invalid selection triggered upstream random legal fallback.",
                        "Ten games across five team pairings; not a ranking or strength claim.",
                        "Not preregistered as a confirmatory comparison."],
    }
    with args.output.open("x") as out:
        out.write(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
