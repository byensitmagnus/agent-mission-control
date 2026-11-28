# Three coding repairs with Luna and Haiku

**Both methods reached the maximum score in all six pairs. We observed no improvement in code correctness on these tasks. Every AMC run included a separate review and took longer than its ordinary counterpart. Two Haiku reviewers approved from reading the code alone.** We scored the code that each agent left on disk. Each pair used the same model, task, starter and allowed tools. The AMC arm also received the public workflow and an instruction to apply it.

## Results

Scores count behavior groups. A full task pass requires 4/4. Click a score to inspect the exact submitted file. Times include work by the lead, waiting for children and final reporting.

| Model | Task | Ordinary | AMC | Ordinary time | AMC time |
|---|---|---:|---:|---:|---:|
| Luna · high | [Delivery replay](cases/delivery/task.md) | [4/4](submissions/luna/plain/delivery.py) | [4/4](submissions/luna/amc/delivery.py) | 75.3 s | 103.6 s |
| Luna · high | [Booking slots](cases/slots/task.md) | [4/4](submissions/luna/plain/slots.py) | [4/4](submissions/luna/amc/slots.py) | 149.6 s | 265.9 s |
| Luna · high | [Mixed VAT margin](cases/margin/task.md) | [4/4](submissions/luna/plain/margin.py) | [4/4](submissions/luna/amc/margin.py) | 97.5 s | 275.9 s |
| Haiku | [Delivery replay](cases/delivery/task.md) | [4/4](submissions/haiku/plain/delivery.py) | [4/4](submissions/haiku/amc/delivery.py) | 17.7 s | 43.4 s |
| Haiku | [Booking slots](cases/slots/task.md) | [4/4](submissions/haiku/plain/slots.py) | [4/4](submissions/haiku/amc/slots.py) | 47.6 s | 99.9 s |
| Haiku | [Mixed VAT margin](cases/margin/task.md) | [4/4](submissions/haiku/plain/margin.py) | [4/4](submissions/haiku/amc/margin.py) | 17.2 s | 50.1 s |

On the primary outcome, both arms passed in **6** pairs, AMC alone in **0**, the ordinary agent alone in **0**, and neither in **0**. All twelve sessions completed. There was one attempt per cell and no rerun after scoring.

| Total for three tasks | Ordinary | AMC | AMC / ordinary |
|---|---:|---:|---:|
| Luna · high | 322.4 s | 645.4 s | 2.00× |
| Haiku | 82.5 s | 193.4 s | 2.34× |

Wall time comes from the host launcher. The [chart source](plot.py) reads the published run records. Regenerate it with `python evals/paired-2026-11/plot.py` in an environment with Matplotlib.

### Haiku cost estimates

After the study, we extracted `total_cost_usd` once from the final top-level Claude Code result for each session. Across the same three passing tasks, the CLI estimated **$0.01524 ordinary** and **$0.04147 with AMC** (about $0.00508 and $0.01382 per solved task). Repeated terminal records were counted once. This is host-reported usage pricing. Actual subscription charges and completeness of child accounting were not independently verified. Luna supplied no comparable dollar receipt. The primary scores and frozen evaluator are unchanged. [Per-run estimates](results.json)

## What happened during review

All six AMC leads opened the supplied skill and requested a separate review. All six ordinary agents had the option to delegate and worked directly. The reviewer used the same model selection as the lead. An approval is a process observation. The offline checks determine the scores above.

On Haiku's margin task the reviewer approved on a static read and reported that its shell check had been denied. The lead compared its fraction-based solution with a decimal reference. The command returned `mismatches 0`. In the same session the lead also called a second child whose only reply was `waiting`. That extra call counts in the machine record and adds no review evidence. The Haiku delivery reviewer also reported a static-only verdict. The ordinary Haiku booking run recorded two command denials under the same tool policy.

The timing and process fields are the authors’ observations from private host logs. The public replay verifies the coding scores. The machine record includes short excerpts from completed child replies. Call and return counts include every child. Haiku's end-of-run permission counter can omit a denial visible inside a child session.

## How the comparison was run

- **Task source.** Three project notes in the team's Obsidian vault supplied the work patterns. We created small Python repairs for stale delivery acknowledgements, Copenhagen booking hours and signed VAT margins. These are synthetic reductions with no customer data. [Task provenance and criteria](PROTOCOL.md)
- **Freeze.** Task texts, broken starters and the independent behavior scorer were committed before the first subject call. The AMC treatment used [candidate.17](https://github.com/byensitmagnus/agent-mission-control/tree/c13bd4b09b445029e1b82d0ed6cefca3c3884f04/skills/agent-mission-control). Both arms received the same base prompt, native tools, ability to self-test and 480-second limit. The final file was graded outside its session. [Frozen fixtures](https://github.com/byensitmagnus/agent-mission-control/commit/c9a67862fe4c9231410d3cb0565d67b8215b672e) · [Host prompts and launcher committed before the first subject call](https://github.com/byensitmagnus/agent-mission-control/blob/0257b8ab45a2c3552d463ad8714a39fb52e475b7/evals/paired-2026-11/run_cell.py)
- **Luna.** Codex CLI 0.149.1 on macOS requested `gpt-5.6-luna` with high reasoning effort for both lead and child. Its event stream confirms completed runs and child activity but does not identify the served model. Each fresh workspace had a fresh session and used the same isolated Codex profile.
- **Haiku.** Claude Code 2.1.332 on Windows requested `haiku` with the host's default effort and the same alias for children. The event stream reported `claude-haiku-5-5`. Each session started in safe mode with the same tool permissions.
- **Order.** Both hosts ran delivery, booking, then margin. Luna started ordinary, AMC, ordinary respectively. Haiku used the reverse order in each pair. Each host ran one session at a time. Compare methods within a model because host and CLI differ between models.
- **Independence.** Each session received its own working directory, the same starter within a task and permission to make local tests. No scorer feedback, sibling outputs or grader vectors were supplied. The graders checked the final artifacts after all sessions. [Machine-readable records](results.json)

## What the tests cover

The controls check that the three broken starters fail and each reference solution passes. An initial isolated Python invocation on Windows hid the installed timezone database and marked all four booking submissions as failing. The published scores use the [timezone dependency specified before the runs](https://github.com/byensitmagnus/agent-mission-control/blob/c9a67862fe4c9231410d3cb0565d67b8215b672e/evals/paired-2026-11/PROTOCOL.md#L19) with the same frozen checks and submitted files. No agent was rerun. The frozen vectors sample the specification. Delivery tests check exponential retry at attempt two but leave the first-attempt delay uncovered. Booking tests use summer and winter dates without exercising the clock-change instant, and the checker requires the exact return type `dict` and rejects subclasses. The very large integer in the margin vectors has zero VAT. These limits and one run per condition restrict the conclusion to the observed examples.

## Reproduce the scores

From the repository root, use Python 3.11 or newer with IANA timezone data. On hosts without that data, install the Python `tzdata` package.

```sh
python -B evals/paired-2026-11/score.py --self-check
python -B evals/paired-2026-11/replay.py
```

The replay verifies the SHA-256 of the frozen protocol, tasks, starters, scorer, launcher and all submitted files, executes it on the frozen vectors and compares the complete score to its record. No API key or live model call is needed. For the method and expected outputs, see the [protocol](PROTOCOL.md), [scorer](score.py) and [twelve submissions](submissions/).
