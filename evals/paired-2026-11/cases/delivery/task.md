# Reconcile delivery receipts

Repair `settle(pending, receipts, now)` in `solution.py`. The queue is an ordered list of distinct records with a string `id`, one-based integer `attempt`, integer `next` (epoch seconds), and arbitrary other fields. Each receipt has `id`, `attempt`, and `status` (integer HTTP status or `None` for a lost reply). It may also have `retry_after` in seconds. Return `(remaining, dead)`, two lists in original queue order. Preserve all unspecified fields and leave both inputs unchanged.

- For each queue record, use only the **first** receipt in input order that matches both its ID and its current attempt. Ignore unknown IDs and receipts for other attempts. With no match, keep the record unchanged.
- A 2xx status or 409 (already accepted) removes the record. A lost reply, 408, 425, 429, or any 5xx status is retryable. All other statuses put the unchanged record into `dead`.
- A retryable failure on attempt 3 or later puts the unchanged record into `dead`. Otherwise keep it with its attempt incremented by one and its `next` set to `now + max(2 ** original_attempt, retry_after)`. Ignore `retry_after` unless it is a nonnegative integer, excluding booleans.
- Receipts acknowledge an already issued attempt. Its prior `next` timestamp does not disqualify a match. Replaying an old batch against the new queue must not consume another attempt.

Use Python 3.11 and its standard library.
