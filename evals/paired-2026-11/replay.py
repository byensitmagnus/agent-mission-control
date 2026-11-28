"""Replay the frozen scorer on all twelve archived submissions."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys

STUDY = Path(__file__).resolve().parent
MODELS = ("luna", "haiku")
CASES = ("delivery", "slots", "margin")
ARMS = ("plain", "amc")


def main():
    report = json.loads((STUDY / "results.json").read_text(encoding="utf-8"))
    frozen = {"PROTOCOL.md", "score.py", "run_cell.py"} | {
        f"cases/{case}/{name}" for case in CASES for name in ("task.md", "solution.py")
    }
    if set(report["frozen_sha256"]) != frozen:
        raise ValueError("Frozen input manifest is incomplete.")
    for name in sorted(frozen):
        if hashlib.sha256((STUDY / name).read_bytes()).hexdigest() != report["frozen_sha256"][name]:
            raise ValueError(f"Frozen input digest mismatch: {name}")

    runs = report["runs"]
    expected = {(model, case, arm) for model in MODELS for case in CASES for arm in ARMS}
    recorded = {(run["host"], run["case"], run["arm"]) for run in runs}
    if recorded != expected or len(runs) != len(expected):
        raise ValueError("Paired matrix is incomplete or contains duplicate rows.")

    subprocess.run([sys.executable, "-B", str(STUDY / "score.py"), "--self-check"], check=True)
    for run in runs:
        model, case, arm = run["host"], run["case"], run["arm"]
        path = STUDY / "submissions" / model / arm / f"{case}.py"
        if hashlib.sha256(path.read_bytes()).hexdigest() != run["sha256"]:
            raise ValueError(f"Submission digest mismatch: {path}")

        check = subprocess.run(
            [sys.executable, "-B", str(STUDY / "score.py"), case, str(path)],
            capture_output=True, text=True, timeout=20,
        )
        if check.returncode not in (0, 1) or not check.stdout.strip():
            raise RuntimeError(f"Scorer failed for {path}: {check.stderr}")
        observed = json.loads(check.stdout)
        if observed != run["score"] or check.returncode != int(not observed["passed"]):
            raise ValueError(f"Score mismatch: {path}")
        print(f"{model:5} {case:8} {arm:5} {observed['groups_passed']}/{observed['groups_total']}")

    print(f"Reproduced the recorded functional scores of {len(runs)} submissions.")


if __name__ == "__main__":
    main()
