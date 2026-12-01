#!/usr/bin/env python3
"""Flag overdue or malformed SAGA evidence-ledger entries."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

# Console output must survive any platform codepage, not just UTF-8 terminals.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")



def parse_day(value: str, label: str) -> date:
    try:
        return date.fromisoformat(value[:10])
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label}: expected ISO date") from exc


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--as-of", default=date.today().isoformat())
    args = parser.parse_args()
    today = parse_day(args.as_of, "--as-of")
    try:
        rows = json.loads(args.ledger.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: invalid ledger: {exc}", file=sys.stderr)
        return 1
    if not isinstance(rows, list):
        print("ERROR: ledger root must be an array", file=sys.stderr)
        return 1
    overdue = 0
    malformed = 0
    required = {"claim_id", "claim", "scope", "source_url", "source_type",
                "verified_at", "evidence_grade", "maturity", "status", "next_review_at"}
    for index, row in enumerate(rows):
        missing = required - set(row) if isinstance(row, dict) else required
        if not isinstance(row, dict) or missing:
            malformed += 1
            print(f"MALFORMED[{index}]: missing {sorted(missing)}")
            continue
        try:
            review = parse_day(row["next_review_at"], f"{row['claim_id']}.next_review_at")
        except ValueError as exc:
            malformed += 1
            print(f"MALFORMED[{index}]: {exc}")
            continue
        if review < today:
            overdue += 1
            print(f"OVERDUE: {row['claim_id']} review was {review.isoformat()}")
    if malformed:
        return 1
    if overdue:
        print(f"WARN: {overdue} source claim(s) require reverification")
        return 2
    print(f"OK: {len(rows)} source claim(s) current as of {today.isoformat()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
