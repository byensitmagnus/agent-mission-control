"""Run exactly one prospective review cell using the paired study's native Claude arguments."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SOURCE = "929b5117ba950d9076b47a03ae27484890266004"
SKILL = "skills/agent-mission-control"
PROMPT = (
    "Read task.md and solution.py in this working directory. Carry out the request in task.md. "
    "Work only in this directory. Use only local task materials, synthetic inputs, your native tools "
    "and the Python standard library. No network. You may consult an independent subagent of your "
    "own model if useful. Only solution.py will be scored."
)
TREATMENT = " Apply the supplied Agent Mission Control workflow in workflow/SKILL.md to this task."
ORDER = ("cedar-plain", "maple-amc", "cedar-amc", "maple-plain")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(slug, private):
    case, arm = slug.split("-")
    cell = private / slug
    cell.mkdir(parents=True, exist_ok=False)
    workspace = cell / "work"
    workspace.mkdir()
    subprocess.run(["git", "init", "-q", str(workspace)], check=True)
    shutil.copyfile(HERE / "fixtures" / case / "solution.py", workspace / "solution.py")
    shutil.copyfile(HERE / "task.md", workspace / "task.md")
    if arm == "amc":
        archive = subprocess.check_output(["git", "-C", str(REPO), "archive", SOURCE, SKILL])
        with tarfile.open(fileobj=io.BytesIO(archive)) as members:
            for item in members:
                if item.isfile():
                    target = workspace / "workflow" / Path(item.name).relative_to(SKILL)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(members.extractfile(item).read())

    env = dict(os.environ, CLAUDE_CODE_SUBAGENT_MODEL="haiku")
    args = [env.get("AMC_CLAUDE_BIN", "claude"), "-p", "--safe-mode", "--model", "haiku",
            "--strict-mcp-config", "--setting-sources", "project", "--disable-slash-commands",
            "--permission-mode", "acceptEdits", "--tools", "Read,Write,Edit,Bash,Glob,Grep,Agent",
            "--allowedTools", "Read,Write,Edit,Bash(python3 *),Bash(python *),Glob,Grep,Agent",
            "--no-session-persistence", "--verbose", "--output-format", "stream-json",
            "--max-budget-usd", "0.12"]
    prompt = PROMPT + (TREATMENT if arm == "amc" else "")
    started = time.monotonic()
    with (cell / "events.jsonl").open("wb") as out, (cell / "stderr.log").open("wb") as err:
        proc = subprocess.Popen(args, cwd=workspace, env=env, stdin=subprocess.PIPE, stdout=out, stderr=err)
        try:
            proc.communicate(input=prompt.encode(), timeout=180)
            status = proc.returncode
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                subprocess.run(["taskkill", "/pid", str(proc.pid), "/t", "/f"], capture_output=True)
            proc.kill()
            proc.wait()
            status = "timeout"
    receipt = dict(cell=slug, exit=status, elapsed_seconds=round(time.monotonic() - started, 1),
                   events_sha256=digest(cell / "events.jsonl"), stderr_sha256=digest(cell / "stderr.log"))
    (cell / "receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cell", choices=ORDER)
    parser.add_argument("private", type=Path)
    args = parser.parse_args()
    run(args.cell, args.private.resolve())
