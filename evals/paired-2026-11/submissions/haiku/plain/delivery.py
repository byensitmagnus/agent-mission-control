import copy


RETRYABLE_STATUSES = {408, 425, 429}


def _is_retryable(status):
    if status is None:
        return True
    return status in RETRYABLE_STATUSES or 500 <= status <= 599


def _valid_retry_after(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def settle(pending, receipts, now):
    # Index receipts by (id, attempt); keep only the first receipt per key.
    by_key = {}
    for receipt in receipts:
        key = (receipt["id"], receipt["attempt"])
        if key not in by_key:
            by_key[key] = receipt

    remaining, dead = [], []
    for row in pending:
        receipt = by_key.get((row["id"], row["attempt"]))
        if receipt is None:
            remaining.append(copy.deepcopy(row))
            continue

        status = receipt["status"]
        if status is not None and (200 <= status <= 299 or status == 409):
            continue  # accepted: remove from queue
        if not _is_retryable(status):
            dead.append(copy.deepcopy(row))
            continue

        original_attempt = row["attempt"]
        if original_attempt >= 3:
            dead.append(copy.deepcopy(row))
            continue

        retry_after = receipt.get("retry_after", 0)
        if not _valid_retry_after(retry_after):
            retry_after = 0

        updated = copy.deepcopy(row)
        updated["attempt"] = original_attempt + 1
        updated["next"] = now + max(2 ** original_attempt, retry_after)
        remaining.append(updated)
    return remaining, dead
