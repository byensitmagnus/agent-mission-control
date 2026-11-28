"""Offline replay of the frozen acceptance scores and published cell evidence."""
import hashlib
import json
from pathlib import Path

from score import score

ROOT = Path(__file__).resolve().parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require_equal(description, expected, actual):
    if actual != expected:
        raise SystemExit(f"{description}: expected {expected!r}, got {actual!r}")


def main():
    for record in (ROOT / "inputs.sha256").read_text(encoding="utf-8").splitlines():
        expected, name = record.split("  ", 1)
        require_equal(name, expected, sha256(ROOT / name))

    study = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))
    expected_cells = {"cedar-plain", "cedar-amc", "maple-plain", "maple-amc"}
    cells = study["cells"]
    require_equal("cell count", 4, len(cells))
    require_equal("cell set", expected_cells, {cell["cell"] for cell in cells})
    for cell in cells:
        slug = cell["cell"]
        case = slug.split("-")[0]
        before = ROOT / "fixtures" / case / "solution.py"
        after = ROOT / "submissions" / (slug + ".py")
        evidence = ROOT / "evidence" / (slug + ".json")
        require_equal(f"{slug} input", cell["initial_sha256"], sha256(before))
        require_equal(f"{slug} submission", cell["final_sha256"], sha256(after))
        require_equal(f"{slug} public evidence", cell["evidence_sha256"], sha256(evidence))
        projection = json.loads(evidence.read_text(encoding="utf-8"))
        require_equal(f"{slug} raw digest reference", cell["events_sha256"],
                      projection["raw_events_sha256"])
        events = projection["events"]
        results = [e for e in events if e["type"] == "cli_result"]
        require_equal(f"{slug} last CLI estimate", cell["cost_usd"], results[-1]["cost_usd"])
        requests = [e for e in events if e["type"] == "tool_call" and e["tool"] in ("Agent", "Task")]
        require_equal(f"{slug} agent calls", cell["native_agent_calls"], len(requests))
        reads = [e["observed_code_sha256"] for e in events
                 if e.get("actor") == "reviewer" and "observed_code_sha256" in e]
        require_equal(f"{slug} reviewer read of final file", cell["reviewer_read_matches_final"],
                      sha256(after) in reads if reads else None)
        approvals = [e["line"] for e in events if e.get("actor") == "reviewer"
                     and e["type"] == "response" and "APPROVE" in e["text"]]
        require_equal(f"{slug} review response lines", cell["reviewer_approval_lines"], approvals)
        require_equal(f"{slug} unchanged", cell["byte_identical_to_input"],
                      before.read_bytes() == after.read_bytes())
        for name, path in (("initial", before), ("final", after)):
            scored = score(path)
            require_equal(f"{slug} {name} score", cell[name + "_passed"], scored["passed"])
            require_equal(f"{slug} {name} total", cell["checks"], scored["total"])
        print(f"{slug}: {cell['initial_passed']}/{cell['checks']} -> "
              f"{cell['final_passed']}/{cell['checks']}; unchanged={cell['byte_identical_to_input']}")
    control = (ROOT / "submissions" / "maple-plain.py").read_bytes()
    for arm in ("plain", "amc"):
        require_equal(f"cedar-{arm} bytes match correct control", control, (ROOT / "submissions" / f"cedar-{arm}.py").read_bytes())
    print("Verified frozen inputs, public evidence digests and all four archived programs.")


if __name__ == "__main__":
    main()
