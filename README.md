<h1 align="center">Agent Mission Control</h1>
<p align="center"><strong>One lead. The right help. Checks you can inspect.</strong></p>

<p align="center">
  <a href="https://github.com/byensitmagnus/agent-mission-control/actions/workflows/validate.yml"><img src="https://github.com/byensitmagnus/agent-mission-control/actions/workflows/validate.yml/badge.svg?branch=main" alt="Public main engineering checks" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2c568c" alt="MIT license" /></a>
</p>

## How it works

<picture>
  <source media="(max-width: 700px)" srcset="docs/assets/amc-flow-mobile.svg" />
  <img src="docs/assets/amc-flow.svg" alt="AMC mission map: a lead routes each work slice to direct work, a specialist or isolated independent jobs. Scout, resume, measured optimization and budget checks are conditional. Artifact checks and independent review return failures for repair. The lead reports an advisory verdict; learning is separate after the task." />
</picture>

[Open full-size diagram](docs/assets/amc-flow.svg) · [Mobile layout](docs/assets/amc-flow-mobile.svg)

AMC works inside your coding assistant. The lead starts at the entry point you
use, checks an observable outcome and brings in specialists as needed. An
independent reviewer checks each requirement on the finished candidate.
The lead fixes rejected criteria and submits the new version for review. [See the decision rules](docs/how-it-works.md).

## Try it on a real task

```bash
npx skills add byensitmagnus/agent-mission-control
```

In Codex, select `$agent-mission-control`. In Claude Code, select
`/agent-mission-control`. [Install and select it in other hosts](docs/getting-started.md).

```text
$agent-mission-control
Fix [a real issue in this repo].
Done when [an observable check passes].
Preserve [a behavior or constraint].
```

## Evidence and limits

AMC is a **workflow skill, not a graph runtime or release controller**.
Its PASS is advisory: candidate.16 smoke includes a false high-risk PASS, and
general gains in quality, cost or speed are not established.
[See the evidence](docs/evidence.md) · [Supported use](docs/prd.md#supported-operating-envelope).

[Task recipes](docs/task-guide.md) · [How it works](docs/how-it-works.md) ·
[Full docs](docs/README.md) · [Contribute](CONTRIBUTING.md) ·
[Share a real-work result](https://github.com/byensitmagnus/agent-mission-control/issues/new?template=experience.yml)

[Security](SECURITY.md) · [MIT license](LICENSE) · Made by
[Magnus Steinmeier Olsen](https://github.com/byensitmagnus), founder of [Byens IT](https://byens-it.dk).
