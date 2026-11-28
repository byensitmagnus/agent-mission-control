<h1 align="center"><img src="docs/assets/cover.jpg" width="800" alt="Agent Mission Control · Adaptive workflows for coding agents"></h1>

<p align="center">A portable skill for coding agents. Give it a task and acceptance criteria.<br>The lead implements the change, checks the result and asks an independent reviewer to try to break it.</p>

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

## Does it improve the code?

We ran three small repairs from real work patterns on two models. Each model received the same starter code, task and tools with and without AMC. A frozen scorer checked the submitted code. A full pass required all four behavior groups on a task.

| Model | Ordinary agent | With AMC |
|---|---:|---:|
| Luna · high | 3/3 | 3/3 |
| Haiku | 3/3 | 3/3 |

Both methods reached the maximum score in all six pairs. We observed no improvement in code correctness on these tasks. Every AMC run included a separate review and took longer than its ordinary counterpart. Two Haiku reviewers approved from reading the code alone. [Read the paired results, inspect the submissions and replay the scores.](evals/paired-2026-11/README.md)

## How it works

The lead starts at the entry point you use. It works directly on sequential changes and delegates bounded jobs when useful. The final reviewer checks the candidate against each requirement. A failed criterion goes back for repair. Missing evidence stays visible in the report. [How AMC makes these decisions](docs/how-it-works.md)

<details>
<summary>View the workflow diagram</summary>

<picture>
  <source media="(max-width: 700px)" srcset="docs/assets/amc-flow-mobile.svg">
  <img src="docs/assets/amc-flow.svg" alt="The lead chooses a work route, integrates the candidate and checks it. A reviewer sends unmet requirements back for repair.">
</picture>

</details>

AMC runs inside your existing assistant. The host supplies models, tools and permissions. An agent's approval is advisory. An earlier migration trial illustrates why the actual checks still matter. [Evidence and limits](docs/evidence.md) · [Supported use](docs/prd.md#supported-operating-envelope)

[Documentation](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Report a real-work result](https://github.com/byensitmagnus/agent-mission-control/issues/new?template=experience.yml) · [Security](SECURITY.md) · [MIT license](LICENSE)

Maintained by [Magnus Steinmeier Olsen](https://github.com/byensitmagnus) and [Byens IT](https://byens-it.dk).
