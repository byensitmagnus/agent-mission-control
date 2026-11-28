"""Score a trusted candidate offline. Python 3.11+ with Europe/Copenhagen tzdata."""
import argparse
import importlib.util
import json
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent


def delivery_cases():
    def row(key="a", attempt=1, at=11):
        return {"id": key, "attempt": attempt, "next": at, "meta": {"tag": key}}

    def receipt(key="a", attempt=1, status=200, **extra):
        return {"id": key, "attempt": attempt, "status": status, **extra}

    retry_rows = [row(str(i), 2) for i in range(6)]
    retry_statuses = [None, 408, 425, 429, 500, 599]
    retry_after = [0, 2, 8, "50", -2, True]
    return {
        "settlement": [
            ("empty", ([], [], 100), ([], [])),
            ("accept-or-dead",
             ([row(str(i)) for i in range(6)],
              [receipt(str(i), status=s) for i, s in enumerate([201, 204, 299, 409, 400, 600])], 100),
             ([], [row("4"), row("5")])),
        ],
        "matching": [
            ("first-current", ([row("a", 2, 999), row("b")],
                               [receipt("a", 1, 204), receipt("a", 2, 503),
                                receipt("a", 2, 204), receipt("other")], 100),
             ([row("a", 3, 104), row("b")], [])),
            ("old-batch", ([row("a", 3, 104), row("b")],
                           [receipt("a", 1, 204), receipt("a", 2, 503),
                            receipt("a", 2, 204), receipt("other")], 100),
             ([row("a", 3, 104), row("b")], [])),
        ],
        "retry-clock": [
            ("retry-window",
             (retry_rows, [receipt(str(i), 2, s, retry_after=h)
                           for i, (s, h) in enumerate(zip(retry_statuses, retry_after))], 100),
             ([row(str(i), 3, t) for i, t in enumerate([104, 104, 108, 104, 104, 104])], [])),
        ],
        "exhaustion-order": [
            ("mixed", ([row("last", 5), row("ok", 3), row("wait"), row("end", 3), row("bad")],
                       [receipt("bad", status=302), receipt("end", 3, None),
                        receipt("ok", 3, 409), receipt("last", 5, 503)], 7),
             ([row("wait")], [row("last", 5), row("end", 3), row("bad")])),
        ],
    }


def slot_cases():
    now = "2026-06-01T06:00:00Z"
    return {
        "local-zone": [
            ("summer", (["2026-06-02T06:00Z", "2026-06-02T14:00Z"], now, []),
             {"2026-06-02": ["08:00"]}),
            ("winter", (["2026-12-01T07:00Z", "2026-12-01T06:00Z"], "2026-11-29T00:00Z", []),
             {"2026-12-01": ["08:00"]}),
        ],
        "notice-horizon": [
            ("notice", (["2026-06-02T06:00Z", "2026-06-02T06:30Z"],
                        "2026-06-01T08:30+02:00", []), {"2026-06-02": ["08:30"]}),
            ("last-local-day", (["2026-03-31T13:30Z", "2026-04-01T06:00Z"],
                                "2026-03-02T23:30Z", []), {"2026-03-31": ["15:30"]}),
        ],
        "business-grid": [
            ("grid-and-closure", (["2026-06-02T07:30+02:00", "2026-06-02T15:30+02:00",
                                   "2026-06-02T16:00+02:00", "2026-06-02T10:15+02:00",
                                   "2026-06-02T12:00:01+02:00", "2026-06-02T12:30:00.000001+02:00",
                                   "2026-06-06T10:00+02:00", "2026-06-03T10:00+02:00"],
                                  now, ["2026-06-03"]), {"2026-06-02": ["15:30"]}),
        ],
        "order-duplicates": [
            ("stable-output", (["2026-06-04T08:30Z", "2026-06-02T11:30Z",
                                "2026-06-02T09:00Z", "2026-06-04T10:30+02:00"], now, []),
             {"2026-06-02": ["11:00", "13:30"], "2026-06-04": ["10:30"]}),
        ],
    }


def margin_cases():
    def vector(name, rows, net, profit, ratio):
        inputs = [dict(gross=g, cost=c, qty=q, vat_bps=b, meta={"sku": "demo"}) for g, c, q, b in rows]
        return name, (inputs,), {"net": net, "profit": profit, "margin_bps": ratio}

    return {
        "aggregate": [
            vector("mixed", [(125, 55, 3, 2500), (700, 500, 1, 0)], 1000, 335, 3350),
            vector("return", [(59, 25, 11, 2500), (55, 30, -3, 1000)], 369, 184, 4986),
        ],
        "round-per-line": [
            vector("round-after-units", [(1, 0, 2, 10000)], 1, 1, 10000),
            vector("round-before-summing", [(1, 0, 1, 10000), (1, 0, 1, 10000)], 2, 2, 10000),
            vector("negative-half", [(1, 1, -1, 10000)], -1, 0, 0),
        ],
        "signed-ratio": [
            vector("positive-tie", [(20000, 19999, 1, 0)], 20000, 1, 1),
            vector("negative-tie", [(20000, 20001, 1, 0)], 20000, -1, -1),
            vector("negative-net", [(121, 100, -1, 1000)], -110, -10, 909),
        ],
        "precision-zero": [
            vector("empty", [], 0, 0, None),
            vector("offset", [(125, 70, 1, 2500), (100, 25, -1, 0)], 0, -45, None),
            vector("above-binary64", [(9007199254740993, 9007199254740992, 1, 0)],
                   9007199254740993, 1, 0),
        ],
    }


TASKS = {
    "delivery": ("settle", delivery_cases),
    "slots": ("availability", slot_cases),
    "margin": ("margin", margin_cases),
}


def load_candidate(path, name):
    spec = importlib.util.spec_from_file_location("paired_candidate", path)
    if spec is None or spec.loader is None:
        raise ValueError("candidate must be a Python file")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, name)


def score(case, candidate):
    name, vectors = TASKS[case]
    groups = {}
    failures = []
    for group, checks in vectors().items():
        groups[group] = True
        for label, original, expected in checks:
            args = deepcopy(original)
            try:
                result = candidate(*args)
                ok = type(result) is type(expected) and result == expected and args == original
                if ok and case == "slots":
                    ok = list(result) == list(expected)
                if ok and case == "margin":
                    ok = all(type(result[key]) is type(value) for key, value in expected.items())
                reason = "output or input preservation" if not ok else ""
            except Exception as exc:
                ok, reason = False, type(exc).__name__
            if not ok:
                groups[group] = False
                failures.append(f"{group}/{label}: {reason}")
    return {"case": case, "entry_point": name, "passed": all(groups.values()),
            "groups": groups, "groups_passed": sum(groups.values()),
            "groups_total": len(groups), "failures": failures}


# Independent positive controls. The score uses the literal vector outputs above.
def reference_delivery(pending, receipts, now):
    remaining, dead = [], []
    for row in pending:
        match = next((r for r in receipts if (r["id"], r["attempt"]) == (row["id"], row["attempt"])), None)
        if match is None:
            remaining.append(row)
            continue
        status = match["status"]
        if status is not None and (200 <= status < 300 or status == 409):
            continue
        transient = status is None or status in {408, 425, 429} or 500 <= status < 600
        if transient and row["attempt"] < 3:
            hint = match.get("retry_after")
            delay = max(2 ** row["attempt"], hint if type(hint) is int else 0)
            remaining.append(dict(row, attempt=row["attempt"] + 1, next=now + delay))
        else:
            dead.append(row)
    return remaining, dead


def reference_slots(starts, now, closed_dates):
    zone = ZoneInfo("Europe/Copenhagen")
    current = datetime.fromisoformat(now)
    earliest = current.astimezone(timezone.utc) + timedelta(hours=24)
    last = current.astimezone(zone).date() + timedelta(days=28)
    valid = set()
    for raw in starts:
        value = datetime.fromisoformat(raw)
        local = value.astimezone(zone)
        day = local.date().isoformat()
        if (value >= earliest and local.date() <= last and day not in closed_dates and local.weekday() < 5
                and 8 <= local.hour < 16 and local.minute in {0, 30} and not local.second and not local.microsecond):
            valid.add((day, local.strftime("%H:%M")))
    output = {}
    for day, clock in sorted(valid):
        output.setdefault(day, []).append(clock)
    return output


def reference_margin(lines):
    def nearest(num, den):
        quotient, rem = divmod(abs(num), abs(den))
        sign = -1 if (num < 0) != (den < 0) else 1
        return sign * (quotient + int(2 * rem >= abs(den)))

    net = sum(nearest(r["gross"] * r["qty"] * 10000, 10000 + r["vat_bps"]) for r in lines)
    profit = net - sum(r["cost"] * r["qty"] for r in lines)
    return {"net": net, "profit": profit, "margin_bps": nearest(profit * 10000, net) if net else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=TASKS)
    parser.add_argument("candidate", nargs="?", type=Path)
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        for case, known_good in [("delivery", reference_delivery), ("slots", reference_slots),
                                 ("margin", reference_margin)]:
            starter = load_candidate(HERE / "cases" / case / "solution.py", TASKS[case][0])
            if score(case, starter)["passed"] or not score(case, known_good)["passed"]:
                raise SystemExit(f"oracle control failed: {case}")
        print("PASS: three defective starters rejected; three independent positive controls accepted")
        return 0
    if args.case is None or args.candidate is None:
        parser.error("supply a case and candidate file, or --self-check")
    try:
        candidate = load_candidate(args.candidate, TASKS[args.case][0])
    except Exception as exc:
        def candidate(*args, error=type(exc).__name__):
            raise ValueError(error)
    result = score(args.case, candidate)
    print(json.dumps(result, sort_keys=True))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
