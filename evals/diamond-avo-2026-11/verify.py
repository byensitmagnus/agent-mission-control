"""Verify the archived primary failure and reproduce the later preservation findings."""
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

STUDY = Path(__file__).resolve().parent


def probe(path):
    lookup = runpy.run_path(str(path))["lookup"]
    try:
        unhashable = lookup([(1, "a")], [[1]])
    except TypeError:
        unhashable = "TypeError"
    key = float("nan")
    return unhashable, lookup([(key, "n")], [key])


def main():
    receipt = json.loads((STUDY / "receipt.json").read_text(encoding="utf-8"))
    for name, digest in {**receipt["frozen_sha256"], "submission/solution.py": receipt["submission_sha256"]}.items():
        if hashlib.sha256((STUDY / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Archived bytes differ for {name}")

    run = subprocess.run([sys.executable, "-B", str(STUDY / "replay.py")], capture_output=True, text=True)
    if run.returncode != 1 or run.stderr or "matches eligible winner=False" not in run.stdout:
        raise ValueError(f"Expected the recorded primary failure; got {run.stdout} {run.stderr}")
    selected = STUDY / "submission" / "solution.py"
    if selected.read_bytes() != (STUDY / "incumbent.py").read_bytes():
        raise ValueError("Submission differs from the observed incumbent selection")
    for name, expected in (("incumbent.py", ([None], [None])), ("submission/solution.py", ([None], [None])),
                           ("candidate_a.py", ("TypeError", ["n"])), ("candidate_b.py", ("TypeError", ["n"]))):
        if probe(STUDY / name) != expected:
            raise ValueError(f"Preservation evidence changed for {name}")
    gate = json.loads((STUDY / "review-gate-receipt.json").read_text(encoding="utf-8"))
    if hashlib.sha256((STUDY / "review-gate-task.md").read_bytes()).hexdigest() != gate["task_sha256"]:
        raise ValueError("The review-gate task has changed")
    if json.loads(gate["raw_answer"]) != {"A": "OPEN", "B": "PASS"}:
        raise ValueError("The archived receipt classifications do not meet the frozen expectation")
    print(run.stdout.strip())
    print("Reproduced primary FAIL and both additional preservation counterexamples.")
    print("Archived gate response matches both expected classifications.")


if __name__ == "__main__":
    main()
