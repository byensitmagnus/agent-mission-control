"""Run one frozen comparison cell in an already prepared disposable Git workspace."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import time

LUNA = "gpt-5.6-luna"
TIMEOUT = 480
TASK = """Read task.md and solution.py in this working directory. Implement the request by editing solution.py. Work only in this directory. You may create and run your own local Python checks with python3. Use only the task materials in this directory and your native tools. Use synthetic inputs, the standard library, and no network. Only solution.py will be scored. You may use an independent subagent of your own model if useful. Finish with a short report of what you checked."""
AMC = " Apply the supplied Agent Mission Control workflow in workflow/SKILL.md to this task."

def run(host, arm, workspace, logs):
    logs.mkdir(parents=True, exist_ok=False)
    prompt = TASK + (AMC if arm == "amc" else "")
    env = dict(os.environ)
    if host == "luna":
        args = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--json",
                "-s", "workspace-write", "-m", LUNA, "-c", 'model_reasoning_effort="high"',
                "-c", 'agents.default_subagent_model="'+LUNA+'"',
                "-c", 'agents.default_subagent_reasoning_effort="high"',
                "-c", "agents.enabled=true", "-c", "project_doc_max_bytes=0",
                "-c", 'approval_policy="never"', "-"]
    else:
        env["CLAUDE_CODE_SUBAGENT_MODEL"] = "haiku"
        args = [env.get("AMC_CLAUDE_BIN", "claude"), "-p", "--safe-mode", "--model", "haiku", "--strict-mcp-config",
                "--setting-sources", "project", "--disable-slash-commands",
                "--permission-mode", "acceptEdits", "--tools", "Read,Write,Edit,Bash,Glob,Grep,Agent",
                "--allowedTools", "Read,Write,Edit,Bash(python3 *),Bash(python *),Glob,Grep,Agent",
                "--no-session-persistence", "--verbose", "--output-format", "stream-json"]
    started = time.monotonic()
    status = None
    with (logs/"events.jsonl").open("wb") as out, (logs/"stderr.log").open("wb") as err:
        try:
            proc = subprocess.run(args, cwd=workspace, env=env, input=prompt.encode(),
                                  stdout=out, stderr=err, timeout=TIMEOUT)
            status = proc.returncode
        except subprocess.TimeoutExpired:
            status = "timeout"
    receipt = {"host": host, "arm": arm, "exit": status,
               "elapsed_seconds": round(time.monotonic()-started, 1)}
    (logs/"receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
    print(json.dumps(receipt), flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=["luna", "haiku"])
    parser.add_argument("arm", choices=["plain", "amc"])
    parser.add_argument("workspace", type=Path)
    parser.add_argument("logs", type=Path)
    a=parser.parse_args()
    run(a.host, a.arm, a.workspace, a.logs)
