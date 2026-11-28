# A faster lookup that changed existing behavior

In one live Haiku run, AMC candidate.18 kept the original implementation. Both index-based alternatives visited **100** source pairs per batch versus **2,000** for the original. Both also changed the behavior for inputs the original accepted. The agent's selection **failed our frozen scorer**, which expected candidate B. The work exposed a gap in that scorer.

| Input | Original and submitted code | Faster candidate B |
|---|---|---|
| Query with a list as its key | Returns `[None]` | Raises `TypeError` |
| Reuse the same NaN object as the stored key and query | Returns `[None]` | Returns `["n"]` |

The original scans for equality. A dictionary requires hashable keys and can match an identical object even when it compares unequal to itself. Candidate A also returns the last value for duplicate keys. The task required keeping the first. These are code-level results that can be reproduced offline. The measured unit was pairs visited on a fixed workload. No application latency was measured.

## What the agent did

1. The lead gave a preservation check and a workload check to separate read-only Haiku workers. Their lifetimes overlapped in the host trace. The workload worker counted visits. The preservation worker confirmed the lead's concern about unhashable inputs.
2. The lead initially selected B. Its first reviewer noted the input-domain change, offered qualified approval and suggested testing a NaN key. The lead executed counterexamples and replaced B with the original.
3. A second reviewer approved the original while marking one criterion partly unverified. Under AMC's all-criteria rule, that reply does **not** establish a final PASS. The deterministic checks establish the behavior of the archived selection.

The host reported **$0.02181** for this 109.3-second session with two investigation workers and two review workers. The command used `haiku`, a USD 0.15 budget setting and a 240-second timeout. All 32 lead and 18 child assistant-message records in this lookup session identified `claude-haiku-5-5`, as did the terminal usage record. The dollar amount is the terminal CLI estimate. Billing and complete child attribution were not independently verified. No comparison of serial versus parallel wall time was run. [Sanitized receipt and event order](receipt.json)

## Follow-up on the contradictory approval

The workflow run used the [initial candidate.18 skill](https://github.com/byensitmagnus/agent-mission-control/tree/1c3e76118446f1cac92fe7169b59ba73b3834cfa/skills/agent-mission-control). After the run, [the revised core](https://github.com/byensitmagnus/agent-mission-control/blob/ba39fd9c8e3c002fd358d43afa176f49b6f6c57b/skills/agent-mission-control/SKILL.md) gained an explicit instruction to inspect per-criterion status before accepting a headline approval. We froze two review receipts and asked for a gate decision on each. The session read the revised skill and returned `OPEN` for A (partial review) and `PASS` for B (complete review). The command requested Haiku and initialized with Haiku, but its assistant messages and terminal usage identified **Sonnet**. We kept the one attempt. It confirms classification by the served model; a Haiku result for this last clarification is unverified. The CLI estimated $0.02906. [Frozen task](review-gate-task.md) · [Raw response and model receipt](review-gate-receipt.json)

## Reproduce both results

```sh
python -B evals/diamond-avo-2026-11/verify.py
```

The verifier checks the frozen file digests, expects the original scorer to reject the submission, and runs both additional counterexamples. Running `replay.py` directly returns exit 1 as recorded. The post-run probes remain separate from the original score. No model access is needed. [Frozen protocol](PROTOCOL.md) · [Task](task.md) · [Submitted code](submission/solution.py)

This was a single explicitly requested use of Context Diamond and AVO-style selection. It demonstrates overlapping jobs and a specific defect found during review. It gives no frequency estimate and does not establish that automatic routing will choose this workflow on another task.
