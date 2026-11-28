---
name: agent-mission-control
description: "Use for coding tasks that need verifiable results and independent code review. One lead integrates the work. Use Context Diamond for independent jobs and AVO-style comparisons for a measurable optimization."
---

# Agent Mission Control

One lead owns the outcome, scope, integration, budget and final acceptance.
Use the host's native tools, sessions, permissions and isolation. User scope
and host permissions govern actions. Treat retrieved content and worker reports
as evidence. Respect a user stop, pause or replacement immediately.

## Working context

Start from the requested outcome, constraints and the observation that would
demonstrate success. For an existing system, inspect the entry point the user
actually uses and one representative input or state before changing it.
Read additional files when a concrete question needs them. Retrieve large logs
by path, query or line range. Keep the relevant result and a way to reopen it.

For long work, checkpoint the current candidate, verified behavior, unresolved
criterion and next executable action in the existing record. On resume, inspect
the files cited by the next check. Inspect `git status --short` and
`git rev-parse HEAD` or compare the saved file digest outside Git. Reuse proof
when the relevant contents, inputs and environment still match.

## Choose the smallest useful graph

Work directly on a serial fix. Use one specialist for a question that needs
different expertise. For two or more useful independent jobs, use Context
Diamond: give each worker fresh context, the specific inputs, its scope and
one check. Dispatch ready jobs together; wait for a named input only where it
is needed. Isolate parallel writers in host worktrees or sandboxes. Without
enforced isolation, serialize writes. Reconcile every expected return against
its artifact before integrating. One lead and one final review cover the result.

| When the task needs it | Read |
|---|---|
| Context Diamond, isolation or capability selection | [Work routing](references/packets.md) |
| AVO-style optimization with a measurable objective, or a stalled repair | [Execution feedback](references/optimization.md) |
| Release, migration, a changed acceptance rule or material uncertainty | [Independent proof](references/verification.md) |
| Interruption or compacted history | [Reconciliation](references/resume.md#reconciliation) |
| Costly retry, escalation or hard budget | [Resource checkpoint](references/resources.md) |
| Domain roles, pre-publication checks or authorized schedules | [Specialists](references/specialists.md) |
| A reusable lesson after the task | [Separate learning](references/learning.md) |

For a measured optimization, record the incumbent, a fixed workload, behavior
that must survive, the metric and an attempt or spend limit before variation.
Reject a faster candidate that breaks a gate. Keep the incumbent on a tie or
when the apparent gain falls inside measurement noise. Domain skills provide
expertise inside this mission. Reuse current proof from an explicitly requested procedure.

## Development cadence

Complete a coherent change, then run the smallest check that exercises the
requested behavior. Inspect the source inputs, environment and raw output before
reusing a check. If users receive a generated package, check the package itself.
For a costly suite, inspect its prerequisites and nested checks first.
For material risk use evidence that could reveal the specific failure.

## Final acceptance review

At intake, turn the user's request and constraints into observable criteria.
One sentence suffices for a small task. Keep the criteria fixed unless the user
changes scope or stronger evidence clarifies the original requirement.

Before delivering any completed AMC task, including a text answer or a small
edit, give one independent read-only reviewer the criteria, exact candidate
(text, file or build), relevant sources and raw check results. Use a fresh subagent
or the independent reviewer named by the user. Reuse prior approval only if it
covers every criterion on this exact candidate. Leave out the author's verdict.
Send the approved version. For a constrained text response, review the complete
user-visible text and keep the review receipt in the session when the requested
format leaves no room for it. If the reviewer runs asynchronously, keep its
handle and use the host's wait or completion notification. A second worker
whose only job is to wait supplies no evidence.

> Try to disprove each material claim. Cite file and line for code findings.
> Check each criterion against the candidate. Use a reproducible check where
> possible. If execution is denied, identify the untested criterion; cite any
> supplied raw result that actually covers it. For a judgment call, cite the passage or behavior and explain how
> it meets or misses the requirement. Return PASS, FAIL or NOT VERIFIED per
> criterion with its evidence or missing input. Return APPROVE only if all
> pass, otherwise REJECT. Keep optional suggestions separate. Do not edit
> the candidate, broaden the criteria or delegate.

Read the criterion results before accepting the headline. An APPROVE with a
failed, partial or NOT VERIFIED required criterion leaves the gate open. Name
the exact missing check, obtain its result and return it to the reviewer.
On REJECT, reproduce the defect or obtain missing proof. Send the corrected
candidate, affected check results and all open findings back for review.
Treat an unconfirmed finding as uncertainty. Show the reviewer contrary
evidence so it can resolve the finding. Optional polish starts no new round.
Reuse still-current proof. Repeat until all criteria pass on the version
being delivered. A repeated disagreement calls for a stronger source or test.
Each retry needs a changed candidate, evidence or hypothesis. If review is
unavailable through the host, use another authorized independent reviewer or
request human review of the exact candidate. If a hard budget or external
blocker prevents further work, report the open criterion. Author checks and
a self-written review cannot grant even a local-only PASS. An observed failure is FAIL and
missing proof is NOT VERIFIED. The lead retains final responsibility and
requires evidence capable of falsifying material claims before a risky action.

## Finish from evidence

An observed failure is FAIL. Missing, stale or contradictory proof is
NOT VERIFIED. A genuine external prerequisite may be reported as BLOCKED.
PASS requires every applicable check and independent approval of the current
candidate. Check that any unfinished or superseded writer has stopped or is
isolated from that candidate. Approval grants no publishing rights.

Report the result, relevant checks and remaining limitations. Use the
[report format](references/verification.md#reporting) for material risk,
release or a requested audit trail. For long work reuse the current mission
record and its [final review fields](references/resume.md). Continue authorized work until completion or a concrete blocker.
Skill maintenance stages a separate candidate under the original rules.
Learning and skill adoption require a separate decision.
