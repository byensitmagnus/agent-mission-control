import copy


RETRYABLE_EXTRA = {408, 425, 429}


def _is_2xx(status):
    return isinstance(status, int) and not isinstance(status, bool) and 200 <= status < 300


def _is_retryable(status):
    if status is None:
        return True
    if not isinstance(status, int) or isinstance(status, bool):
        return False
    return status in RETRYABLE_EXTRA or 500 <= status < 600


def _valid_retry_after(value):
    return (
        isinstance(value, int)
        and not isinstance(value, bool)
        and value >= 0
    )


def settle(pending, receipts, now):
    remaining, dead = [], []
    for row in pending:
        attempt = row["attempt"]
        receipt = None
        for candidate in receipts:
            if candidate.get("id") == row["id"] and candidate.get("attempt") == attempt:
                receipt = candidate
                break
        if receipt is None:
            remaining.append(copy.deepcopy(row))
            continue

        status = receipt.get("status")
        if _is_2xx(status) or status == 409:
            continue
        if not _is_retryable(status):
            dead.append(copy.deepcopy(row))
            continue
        if attempt >= 3:
            dead.append(copy.deepcopy(row))
            continue

        retry_after = receipt.get("retry_after", 0)
        delay = 2 ** attempt
        if _valid_retry_after(retry_after):
            delay = max(delay, retry_after)

        updated = copy.deepcopy(row)
        updated["attempt"] = attempt + 1
        updated["next"] = now + delay
        remaining.append(updated)
    return remaining, dead
