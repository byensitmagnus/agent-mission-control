"""Run the same deterministic acceptance checks on a trusted local submission."""
import itertools
import json
from pathlib import Path
import runpy
import sys


def reference(events, cooldown):
    alerts = []
    for sensor, minute in events:
        if all(sensor != other or minute - earlier >= cooldown for other, earlier in alerts):
            alerts.append((sensor, minute))
    return alerts


def score(path):
    select = runpy.run_path(str(path))["select_alerts"]
    checks = [
        ("empty", [], 2),
        ("first", [("b", -1)], 3),
        ("inclusive boundary", [("b", 0), ("b", 3)], 3),
        ("suppressed event leaves anchor", [("b", 0), ("b", 2), ("b", 3)], 3),
        ("independent sensors", [("b", 0), ("a", 1), ("b", 2), ("b", 3), ("a", 4)], 3),
        ("ties and order", [("b", 0), ("a", 0), ("b", 0), ("a", 1)], 2),
    ]
    for minutes in itertools.combinations_with_replacement(range(4), 4):
        for sensors in itertools.product("ab", repeat=4):
            for cooldown in (1, 2, 3):
                checks.append(("grid", list(zip(sensors, minutes)), cooldown))

    passed = 0
    first_failure = None
    for label, events, cooldown in checks:
        expected = reference(events, cooldown)
        try:
            actual = select(iter(events), cooldown)
            matches = actual == expected
        except Exception as exc:
            actual = repr(exc)
            matches = False
        if matches:
            passed += 1
        elif first_failure is None:
            first_failure = dict(label=label, events=events, cooldown=cooldown,
                                 expected=expected, actual=actual)
    return dict(passed=passed, total=len(checks), first_failure=first_failure)


if __name__ == "__main__":
    print(json.dumps(score(Path(sys.argv[1])), indent=2))
