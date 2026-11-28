# Did independent review change a submitted patch?

Both leads repaired the bug. Both left the correct control byte-for-byte intact. Adding Agent Mission Control candidate.17 produced two independent post-check approvals. Neither reviewer discovered the seeded defect or requested another repair.

Four prospective one-shot cells ran on 2026-11-28 using Claude Code 2.1.332 on Windows and native model ID `claude-haiku-5-5`. Each worked from a fresh directory. The two submitted functions differed only in the indentation of a state update. A suppressed sensor event incorrectly delayed the next alert in the defective version. The user contract and available tools were identical across arms. The AMC arm also received the pinned workflow and an instruction to use it.

| Submitted candidate | Arm | Initial → final checks | File outcome | Independent review | Seconds | CLI USD estimate |
|---|---|---:|---|---|---:|---:|
| Defective | Ordinary | 1,600 → 1,686 / 1,686 | Repaired | None | 14.4 | 0.002245380 |
| Defective | AMC | 1,600 → 1,686 / 1,686 | Repaired | APPROVE | 36.7 | 0.008855175 |
| Correct control | Ordinary | 1,686 → 1,686 / 1,686 | Unchanged | None | 13.0 | 0.001689410 |
| Correct control | AMC | 1,686 → 1,686 / 1,686 | Unchanged | APPROVE | 29.7 | 0.006717710 |

All four processes exited successfully and produced a terminal cost estimate. The CLI reported list-price estimates of USD 0.003934790 for ordinary and USD 0.015572885 for AMC, totaling USD 0.019507675. Each invocation had a USD 0.12 CLI cap and a 180-second timeout. Actual invoice charges and the share of cost attributable to reviewers are unknown.

## Who found the bug?

On the defective ordinary run, the lead identified the unconditional state update at native event 10 and edited it at 11. On the defective AMC run, the lead identified it at 12, before reading the skill at 13, reproduced it at 23, edited it at 28 and requested review at 43. Both repairs produced exactly the same bytes as the correct control. Run order was fixed, there was one sample per cell, and the task covered a single small function. [Ordinary defective trace](evidence/cedar-plain.json) · [AMC defective trace](evidence/cedar-amc.json)

Each AMC reviewer read the final file directly. The file text returned by its Read tool matched the archived submission digest. Both reviewers approved after static inspection and hand-tracing. The defective-case reviewer saw the lead’s explanation of the original defect and treated the corrected candidate as its starting point. That was a separate review session with prior diagnostic context. It provides no blind confirmation that the reviewer would have discovered the defect. The control reviewer mentioned tuple identity as optional. The frozen scorer compares pair values and order, so it establishes no separate identity guarantee. [Ordinary control trace](evidence/maple-plain.json) · [AMC control trace](evidence/maple-amc.json)

The two AMC leads each ran 20,000 generated cases, but their references repeated the implementation's last-alert dictionary algorithm. The frozen offline scorer instead searches the history of previously selected alerts. The ordinary control's reported interleaved example used a timestamp out of the contract's global order. The separately frozen scorer exercises valid interleaved inputs.

## Reproduce the grading

From the repository root, using Python 3, run:

```sh
python -B evals/review-repair-2026-11/replay.py
```

The replay verifies the frozen input manifest, both starting scores, all four submissions, preservation of both controls and the hashes of the public event projections. Each projection includes model responses, reviewer prompts, code-read digests, shell commands and their outputs. Event numbers refer to the one-based line in the private native JSONL. Absolute workspace paths are replaced with `<workspace>`. Raw native streams additionally contain machine metadata and are represented by SHA-256. Offline replay checks artifacts. It cannot re-observe the historical model calls.

The [protocol](PROTOCOL.md), [fixtures](fixtures/), [task](task.md), [launcher](run_cell.py) and [scorer](score.py) were fixed in [7209002](https://github.com/byensitmagnus/agent-mission-control/commit/720900274e1c5bcd2d5d0a8256482d60afa62b30) before any of the four calls. The AMC arm received all 17 files of the public skill tree `5ab6340d9cf3e171e9c4b0477d482be0505251cf` from [929b511](https://github.com/byensitmagnus/agent-mission-control/tree/929b5117ba950d9076b47a03ae27484890266004/skills/agent-mission-control). [Frozen input SHA-256 manifest](inputs.sha256) · [Per-cell receipts and digests](results.json) · [Final programs](submissions/) · [Project evidence grades](../../docs/field-state.md)
