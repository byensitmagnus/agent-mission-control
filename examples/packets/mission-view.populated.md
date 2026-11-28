schema_version: 2
overall: NOT VERIFIED

# Mission View — populated demonstration, not live evidence

## Goal / Definition of Done

Fix the disposable transport deadline check; preserve retry semantics. Done
means before/equal/after boundary checks pass with independent review.

## Base and candidate

Current artifact: NOT VERIFIED; commit/snapshot and dirty state have not been captured.
Base: NOT VERIFIED; root must capture HEAD and workspace snapshot before edits.
Candidate: 1, parent is the captured baseline; hypothesis: strict deadline
comparison rejects expired work without changing retry behavior. Maximum: 2.

## Hard gates

| Gate | Status | Evidence |
|---|---|---|
| Deadline behavior | NOT VERIFIED | No executed boundary check |
| Retry behavior preserved | NOT VERIFIED | No executed regression check |
| Independent review | NOT VERIFIED | No packet received |
| Root runtime verification | NOT VERIFIED | No current artifact |

## Authority

Authorized: read and edit disposable fixture files; run local checks.
Forbidden: external mutations, credentials, push, deploy and destructive work.
Evaluator and authority belong to root; workers cannot change them.

## Jobs

| Job | Agent | Required | Lifecycle | Verdict | Writable owned scope |
|---|---|---|---|---|---|
| Deadline investigation | Unassigned | yes | queued | NOT VERIFIED | none |
| Retry investigation | Unassigned | no | queued | NOT VERIFIED | none |
| Implementation and integration | Root | yes | queued | NOT VERIFIED | transport.py and local checks |
| Independent review | Unassigned | yes | queued | NOT VERIFIED | none |

## Decisions and evidence

No implementation decision yet. Root must inspect the source and freeze the
baseline before starting jobs. This populated demonstration makes no live claims.
The investigations share read access to transport.py and retry.py; review shares
read access to the candidate. None of those read-only jobs owns writable paths.

Edges: the deadline and retry investigations need no earlier output, so they
may run in parallel. Implementation is sequential and needs their evidence
results and the captured baseline. Review is sequential and needs the
implementation candidate.

## Final review

Reviewer: NOT VERIFIED
Reviewed artifact: NOT VERIFIED
Decision: NOT VERIFIED
Evidence: NOT VERIFIED

## Blockers

None established. Missing evidence must be gathered; it is not a user blocker.

## Next action

Root captures git status, HEAD and fixture digest, then reads the deadline rule.

## Last verified

Commit/snapshot: NOT VERIFIED. UTC timestamp: NOT VERIFIED.
