def settle(pending, receipts, now):
    first_receipt = {}
    for receipt in receipts:
        key = (receipt["id"], receipt["attempt"])
        if key not in first_receipt:
            first_receipt[key] = receipt

    remaining, dead = [], []
    for row in pending:
        receipt = first_receipt.get((row["id"], row["attempt"]))
        if receipt is None:
            remaining.append(row)
            continue

        status = receipt["status"]
        if status == 409 or (
            status is not None and 200 <= status <= 299
        ):
            continue

        retryable = (
            status is None
            or status in (408, 425, 429)
            or 500 <= status <= 599
        )
        if not retryable or row["attempt"] >= 3:
            dead.append(row)
            continue

        original_attempt = row["attempt"]
        updated = row.copy()
        updated["attempt"] = original_attempt + 1

        retry_after = receipt.get("retry_after")
        if (
            isinstance(retry_after, int)
            and not isinstance(retry_after, bool)
            and retry_after >= 0
        ):
            delay = max(2 ** original_attempt, retry_after)
        else:
            delay = 2 ** original_attempt
        updated["next"] = now + delay
        remaining.append(updated)
    return remaining, dead
