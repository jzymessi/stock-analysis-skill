#!/usr/bin/env python3
"""Simple weighted stock-research score helper.

This script intentionally avoids fetching market data. It scores analyst-provided
section ratings so the skill can remain data-source agnostic.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass


WEIGHTS = {
    "industry": 0.12,
    "business_model": 0.18,
    "management": 0.12,
    "financial_quality": 0.22,
    "valuation": 0.18,
    "thesis": 0.10,
    "risk": 0.08,
}


@dataclass
class ScoreResult:
    total: float
    rating: str
    confidence_note: str


def rating_from_score(score: float) -> str:
    if score >= 8.0:
        return "A / Strong candidate"
    if score >= 6.5:
        return "B / Watchlist"
    if score >= 5.0:
        return "C / Speculative"
    return "D / Avoid"


def score(values: dict[str, float]) -> ScoreResult:
    missing = [key for key in WEIGHTS if key not in values]
    if missing:
        raise ValueError(f"Missing section scores: {', '.join(missing)}")

    for key, value in values.items():
        if key not in WEIGHTS:
            raise ValueError(f"Unknown section score: {key}")
        if value < 0 or value > 10:
            raise ValueError(f"{key} must be between 0 and 10")

    total = sum(values[key] * weight for key, weight in WEIGHTS.items())
    confidence_note = "Higher confidence requires fresh filings, current price data, and clear source dates."
    return ScoreResult(round(total, 2), rating_from_score(total), confidence_note)


def main() -> None:
    parser = argparse.ArgumentParser(description="Score a stock analysis from 0-10 section scores.")
    parser.add_argument("scores_json", help="JSON object with section scores, e.g. '{\"industry\":7,...}'")
    args = parser.parse_args()

    result = score(json.loads(args.scores_json))
    print(json.dumps(result.__dict__, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

