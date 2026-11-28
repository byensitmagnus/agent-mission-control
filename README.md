<h1 align="center">Agent Mission Control</h1>
<p align="center"><img src="docs/assets/cover.jpg" width="760" alt="Adaptive workflows for coding agents"></p>

<p align="center">An open-source coding agent skill tested in Claude Code and Codex, with setup guides for Cursor, Grok and Kimi.<br>Give it a coding task. One lead delivers the patch, runs the checks and requests independent code review.</p>

<p align="center">
  <a href="https://github.com/byensitmagnus/agent-mission-control/actions/workflows/validate.yml"><img src="https://github.com/byensitmagnus/agent-mission-control/actions/workflows/validate.yml/badge.svg?branch=main" alt="Engineering checks and coding replays on main"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6e56cf" alt="MIT license"></a>
</p>
<p align="center"><a href="docs/getting-started.md">Installation</a> · <a href="evals/paired-2026-11/README.md">Luna &amp; Haiku results</a> · <a href="docs/task-guide.md">Task recipes</a></p>

## Quick start

```sh
npx skills add byensitmagnus/agent-mission-control
```

Select `$agent-mission-control` in Codex or `/agent-mission-control` in Claude Code. Try it on a change with an observable result.

```text
Fix the retry queue. Replaying a receipt from a previous attempt must leave
the current attempt untouched. Preserve delivery order and show the check.
```

## Coding agent benchmarks

**A faster lookup broke an existing case.** In a candidate.18 Haiku session, two workers inspected behavior and workload in parallel. An indexed implementation cut source visits from 2,000 to 100. It also threw an exception on a query the original accepted. The lead tested the counterexample and kept the original. Our frozen scorer marked the submission as a failure because its expected winner passed the workload but its checks missed this change in behavior. You can reproduce both results. The host estimated $0.02181 for this run. [Inspect the code, counterexamples and review findings](evals/diamond-avo-2026-11/README.md).

**Three paired repairs on candidate.17.** We ran three small repairs from real work patterns on two models. Each model received the same starter code, task and tools with and without AMC. A frozen scorer checked the submitted code. A full pass required all four behavior groups on a task.

| Model | Ordinary agent | With AMC |
|---|---:|---:|
| Luna · high (requested) | 3/3 | 3/3 |
| Haiku | 3/3 | 3/3 |

Both methods reached the maximum score in all six pairs. We observed no improvement in code correctness on these tasks. Every AMC run included a separate review and took longer than its ordinary counterpart. Two Haiku reviewers approved from reading the code alone. The older review receipts do not establish that candidate.18’s stricter acceptance gate would pass. The Luna host reported activity but did not identify the served model. [Read the paired results, inspect the submissions and replay the scores.](evals/paired-2026-11/README.md)

![Time for three repairs in minutes. Luna took 5.4 without AMC and 10.8 with AMC. Haiku took 1.4 without AMC and 3.2 with AMC.](evals/paired-2026-11/elapsed-time.png)

In a separate candidate.17 Haiku test with a seeded cooldown bug and a correct control, both methods repaired the bug and kept the control intact. Four sessions together had a CLI estimate of $0.01951. [Replay the cooldown cases](evals/review-repair-2026-11/README.md).

## How AMC works

- **Context Diamond** lets the lead send independent questions to subagents with fresh context. Each returns a finding or patch with evidence. The lead joins the results before dependent work starts.
- **AVO-style optimization** compares small variations against a frozen workload and correctness checks. A faster variant that changes required behavior is rejected.
- **Independent code review** tests the finished candidate against the user’s criteria. The lead repairs failed criteria and submits the corrected artifact for review. [Workflow and examples](docs/how-it-works.md)

<details>
<summary>View the workflow diagram</summary>

<picture>
  <source media="(max-width: 700px)" srcset="docs/assets/amc-flow-mobile.svg">
  <img src="docs/assets/amc-flow.svg" alt="The lead chooses a work route, integrates the candidate and checks it. A reviewer sends unmet requirements back for repair.">
</picture>

</details>

AMC runs inside your existing assistant. The host supplies models, tools and permissions. An agent's approval is advisory. An earlier migration trial illustrates why the actual checks still matter. [Evidence and limits](docs/evidence.md) · [Supported use](docs/prd.md#supported-operating-envelope)

If AMC helped you finish a change, star the repository to find it again or share the case with the maintainers.

[Documentation](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Report a real-work result](https://github.com/byensitmagnus/agent-mission-control/issues/new?template=experience.yml) · [Security](SECURITY.md) · [MIT license](LICENSE)

Maintained by [Magnus Steinmeier Olsen](https://github.com/byensitmagnus) and [Byens IT](https://byens-it.dk).
