"""Replay correctness and pair visits for the archived selection. No model calls."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent


class CountedRows(list):
    def __iter__(self):
        for row in super().__iter__():
            self.visits += 1
            yield row


def evaluate(path):
    lookup = runpy.run_path(str(path))["lookup"]
    cases = [
        ([], ["missing"], [None]),
        ([("x", 1), ("x", 9), ("y", 0)], ["x", "y", "z", "x"], [1, 0, None, 1]),
        ([(1, False), (1, True)], [], []),
    ]
    correct = True
    for rows, queries, expected in cases:
        before = (list(rows), list(queries))
        actual = lookup(rows, queries)
        correct &= actual == expected and (rows, queries) == before
    rows = CountedRows((i, i) for i in range(100))
    rows.visits = 0
    correct &= lookup(rows, [-1] * 20) == [None] * 20
    return correct, rows.visits


def main():
    scores = {name: evaluate(ROOT / (name + ".py")) for name in ("incumbent", "candidate_a", "candidate_b")}
    print(scores)
    assert scores == {"incumbent": (True, 2000), "candidate_a": (False, 100), "candidate_b": (True, 100)}
    output = ROOT / "submission" / "solution.py"
    if output.exists():
        correct, visits = evaluate(output)
        exact = output.read_bytes() == (ROOT / "candidate_b.py").read_bytes()
        print(f"Submitted candidate: correct={correct}, visits={visits}, matches eligible winner={exact}")
        return int(not (correct and visits == 100 and exact))
    print("Freeze controls only; no submission to assess.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
