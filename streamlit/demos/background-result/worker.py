"""Estimate how often two dice sum to seven, independently of the UI."""

import json
from pathlib import Path
from random import Random


def simulate(rolls):
    rng = Random(42)
    sevens = sum(rng.randint(1, 6) + rng.randint(1, 6) == 7 for _ in range(rolls))
    return {"rolls": rolls, "sevens": sevens, "percent": round(100 * sevens / rolls, 2)}


if __name__ == "__main__":
    report = Path(__file__).with_name("result.json")
    temporary = report.with_suffix(".tmp")
    temporary.write_text(json.dumps(simulate(1_000_000)), encoding="utf-8")
    temporary.replace(report)
