#!/usr/bin/env python3
"""Python Cron Studio CLI — المبرمج مرتضى / Programmer Mortada.

Real cron expression analysis with the standard library only.

Examples:
    python3 cron_studio.py "30 2 * * 1-5" --next 10
    python3 cron_studio.py "0 0 29 2 *" --next 3 --from 2026-01-01T00:00
    python3 cron_studio.py "*/15 * * * *" --check          # CI exit code
    python3 cron_studio.py "0 2 * * *" --overlap "30 2 * * 1-5" --days 30
    python3 cron_studio.py "@daily" --stats

Standard cron semantics: when both day-of-month and day-of-week are
restricted, a day matches when EITHER matches (OR rule). Names JAN-DEC /
SUN-SAT and @daily-style aliases are supported. L, W, # and a seconds
field are rejected with a clear error instead of being guessed.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timedelta

MONTHS = {n: i + 1 for i, n in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN",
     "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"])}
DOWS = {n: i for i, n in enumerate(
    ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"])}
ALIASES = {
    "@yearly": "0 0 1 1 *", "@annually": "0 0 1 1 *",
    "@monthly": "0 0 1 * *", "@weekly": "0 0 * * 0",
    "@daily": "0 0 * * *", "@midnight": "0 0 * * *",
    "@hourly": "0 * * * *",
}
FIELDS = [  # key, min, max, names
    ("minute", 0, 59, None), ("hour", 0, 23, None),
    ("dom", 1, 31, None), ("month", 1, 12, MONTHS),
    ("dow", 0, 7, DOWS),
]


class CronError(ValueError):
    pass


def _value(tok, key, names):
    up = tok.upper()
    if names and up in names:
        return names[up]
    if not (tok.isascii() and tok.isdigit()) or len(tok) > 9:
        raise CronError(f"{key}: unrecognized value {tok!r}")
    return int(tok)


def parse_field(text, key, lo, hi, names):
    values = set()
    if text in ("*", "?"):
        return {(0 if key == "dow" and v == 7 else v)
                for v in range(lo, hi + 1)}, False
    for part in text.split(","):
        if not part:
            raise CronError(f"{key}: empty list item in {text!r}")
        base, step = part, 1
        if "/" in part:
            seg = part.split("/")
            if len(seg) != 2 or not (seg[1].isascii() and seg[1].isdigit()) or len(seg[1]) > 9:
                raise CronError(f"{key}: invalid step in {part!r}")
            base, step = seg[0], int(seg[1])
            if step < 1:
                raise CronError(f"{key}: step must be >= 1 in {part!r}")
        if base in ("*", "?"):
            a, b = lo, hi
        elif "-" in base:
            seg = base.split("-")
            if len(seg) != 2:
                raise CronError(f"{key}: invalid range {part!r}")
            a, b = _value(seg[0], key, names), _value(seg[1], key, names)
            if a > b:
                raise CronError(f"{key}: range start > end in {part!r}")
        else:
            a = _value(base, key, names)
            if a < lo or a > hi:
                raise CronError(f"{key}: {part!r} out of range {lo}-{hi}")
            b = hi if "/" in part else a
        if a < lo or b > hi:
            raise CronError(f"{key}: {part!r} out of range {lo}-{hi}")
        for v in range(a, b + 1, step):
            values.add(0 if key == "dow" and v == 7 else v)
    if not values:
        raise CronError(f"{key}: no values in {text!r}")
    return values, True


class Cron:
    def __init__(self, expr: str):
        e = " ".join(expr.strip().split())
        if not e:
            raise CronError("expression is empty")
        if e.startswith("@"):
            if e.lower() not in ALIASES:
                raise CronError(f"unknown alias {e!r}")
            e = ALIASES[e.lower()]
        parts = e.split(" ")
        if len(parts) != 5:
            raise CronError(
                f"exactly 5 fields required, found {len(parts)}")
        self.expr = e
        self.fields = {}
        for (key, lo, hi, names), text in zip(FIELDS, parts):
            self.fields[key] = parse_field(text, key, lo, hi, names)
        self.times = sorted(
            (h, m) for h in self.fields["hour"][0]
            for m in self.fields["minute"][0])

    def day_matches(self, day) -> bool:
        if day.month not in self.fields["month"][0]:
            return False
        dom_vals, dom_r = self.fields["dom"]
        dow_vals, dow_r = self.fields["dow"]
        cron_dow = (day.weekday() + 1) % 7  # Mon=0 -> Sun=0
        dom_m, dow_m = day.day in dom_vals, cron_dow in dow_vals
        if dom_r and dow_r:
            return dom_m or dow_m
        if dom_r:
            return dom_m
        if dow_r:
            return dow_m
        return True

    def next_runs(self, start: datetime, count: int):
        runs, day = [], start.date()
        floor = start.replace(second=0, microsecond=0) + timedelta(minutes=1)
        for _ in range(366 * 100):
            if len(runs) >= count:
                break
            if self.day_matches(day):
                for h, m in self.times:
                    t = datetime(day.year, day.month, day.day, h, m)
                    if t >= floor:
                        runs.append(t)
                        if len(runs) >= count:
                            break
            day += timedelta(days=1)
        return runs

    def runs_in_window(self, start: datetime, days: int) -> int:
        end = start + timedelta(days=days)
        n, day = 0, start.date()
        for _ in range(days + 2):
            if self.day_matches(day):
                for h, m in self.times:
                    t = datetime(day.year, day.month, day.day, h, m)
                    if start < t <= end:
                        n += 1
            day += timedelta(days=1)
        return n


def overlap(a: Cron, b: Cron, start: datetime, days: int, cap=20):
    hits, total = [], 0
    end = start + timedelta(days=days)
    b_set = set(b.times)
    day = start.date()
    for _ in range(days + 2):
        if a.day_matches(day) and b.day_matches(day):
            for h, m in a.times:
                if (h, m) in b_set:
                    t = datetime(day.year, day.month, day.day, h, m)
                    if start < t <= end:
                        total += 1
                        if len(hits) < cap:
                            hits.append(t)
        day += timedelta(days=1)
    return total, hits


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Python Cron Studio — Programmer Mortada")
    ap.add_argument("expression", help='cron expression, e.g. "30 2 * * 1-5"')
    ap.add_argument("--next", type=int, default=5, metavar="N",
                    help="show next N runs (default 5)")
    ap.add_argument("--from", dest="start", default=None,
                    help="start datetime ISO, e.g. 2026-01-01T00:00")
    ap.add_argument("--check", action="store_true",
                    help="validate only; exit 0 if valid, 2 if not (CI)")
    ap.add_argument("--stats", action="store_true",
                    help="runs in next 7/30/365 days")
    ap.add_argument("--overlap", default=None, metavar="EXPR",
                    help="second expression to check collisions with")
    ap.add_argument("--days", type=int, default=30,
                    help="collision window in days (default 30)")
    args = ap.parse_args(argv)
    try:
        cron = Cron(args.expression)
        other = Cron(args.overlap) if args.overlap else None
    except CronError as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 2
    if args.check:
        print(f"VALID: {cron.expr}")
        return 0
    if args.next < 1 or args.days < 1:
        print("INVALID: --next and --days must be >= 1", file=sys.stderr)
        return 2
    try:
        start = (datetime.fromisoformat(args.start)
                 if args.start else datetime.now())
    except ValueError:
        print(f"INVALID: --from {args.start!r} is not an ISO datetime",
              file=sys.stderr)
        return 2
    if start.tzinfo is not None:
        start = start.astimezone().replace(tzinfo=None)
    print(f"Expression: {cron.expr}")
    runs = cron.next_runs(start, args.next)
    if not runs:
        print("WARNING: this schedule never runs (no matching date).")
    for i, run in enumerate(runs, 1):
        print(f"{i:>3}. {run:%Y-%m-%d %H:%M} ({run:%A})")
    if args.stats:
        for d in (7, 30, 365):
            print(f"Runs in next {d} days: {cron.runs_in_window(start, d)}")
    if other:
        total, hits = overlap(cron, other, start, args.days)
        print(f"Collisions with {other.expr!r} in {args.days} days: {total}"
              + (" (first 20 shown)" if total > len(hits) else ""))
        for t in hits:
            print(f"  {t:%Y-%m-%d %H:%M} ({t:%A})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
