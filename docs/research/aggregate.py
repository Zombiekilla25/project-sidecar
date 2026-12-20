"""Build a public report from privately reviewed, opt-in task confirmations.

Read a complete JSON Lines ledger from standard input. Never commit the input.
Run with Python 3.10 or later. This tool does not contact a provider.
"""
from datetime import date, datetime, timezone
import argparse
import json
import sys

AREAS = {"cancer", "alzheimers", "parkinsons", "other", "unclassified"}
FIELDS = {"id", "area", "date", "seconds", "status", "consented"}


def checked_date(value):
    if type(value) is not str or date.fromisoformat(value).isoformat() != value:
        raise ValueError("Invalid UTC date")
    return value


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate field")
    return result


def aggregate(lines, through):
    if checked_date(through) > datetime.now(timezone.utc).date().isoformat():
        raise ValueError("Cannot report future dates")
    seen, days = {}, {}
    for n, line in enumerate(lines, start=1):
        try:
            rec = json.loads(line, object_pairs_hook=unique_fields)
            if type(rec) is not dict or set(rec) != FIELDS:
                raise ValueError
            key = rec["id"]
            if type(key) is not str or not key or key.strip() != key:
                raise ValueError
            if type(rec["consented"]) is not bool or rec["status"] not in (
                    "confirmed", "pending", "rejected", "test"):
                raise ValueError
            if rec["area"] is not None and rec["area"] not in AREAS:
                raise ValueError
            if type(rec["seconds"]) is not int or rec["seconds"] < 0:
                raise ValueError
            if key in seen:
                if rec != seen[key]:
                    raise ValueError
                continue
            seen[key] = rec
            if not rec["consented"] or rec["status"] != "confirmed":
                continue
            stamp = checked_date(rec["date"])
            if rec["seconds"] == 0 or stamp > through:
                raise ValueError
            area = rec["area"] or "unclassified"
            bucket = days.setdefault((stamp, area), dict(date=stamp, area=area, tasks=0, seconds=0))
            bucket["tasks"] += 1
            bucket["seconds"] += rec["seconds"]
        except (TypeError, ValueError, OverflowError, RecursionError):
            raise ValueError(f"Invalid or conflicting record on line {n}") from None
    if sum(row["seconds"] for row in days.values()) > 2**53 - 1:
        raise ValueError("Total exceeds the report format")
    return dict(schema="sidecar-research-v1", through=through, days=[days[k] for k in sorted(days)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", required=True, help="Last reporting date in UTC, YYYY-MM-DD")
    args = parser.parse_args()
    try:
        output = aggregate(sys.stdin, args.through)
    except (ValueError, UnicodeError):
        sys.exit("Report withheld. Check dates, fields, task IDs and totals in the private ledger.")
    print(json.dumps(output, indent=2))
