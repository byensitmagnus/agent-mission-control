def settle(pending, receipts, now):
    # Index by both fields that identify the attempt.  ``setdefault`` keeps
    # the first matching receipt when a batch contains duplicates.
    by_attempt = {}
    for receipt in receipts:
        by_attempt.setdefault((receipt["id"], receipt["attempt"]), receipt)

    remaining, dead = [], []
    for row in pending:
        receipt = by_attempt.get((row["id"], row["attempt"]))
        if receipt is None:
            remaining.append(row)
            continue

        status = receipt["status"]
        if status == 409 or (status is not None and 200 <= status <= 299):
            continue

        retryable = (
            status is None
            or status in (408, 425, 429)
            or 500 <= status <= 599
        )
        if not retryable:
            dead.append(row)
            continue

        original_attempt = row["attempt"]
        if original_attempt >= 3:
            dead.append(row)
            continue

        retry_after = receipt.get("retry_after")
        if not isinstance(retry_after, int) or isinstance(retry_after, bool) or retry_after < 0:
            retry_after = 0

        updated = dict(row)
        updated["attempt"] = original_attempt + 1
        updated["next"] = now + max(2 ** original_attempt, retry_after)
        remaining.append(updated)

    return remaining, dead
