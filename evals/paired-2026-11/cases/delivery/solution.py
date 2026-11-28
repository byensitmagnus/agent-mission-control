def settle(pending, receipts, now):
    by_id = {receipt["id"]: receipt for receipt in receipts}
    remaining, dead = [], []
    for row in pending:
        receipt = by_id.get(row["id"])
        if receipt is None:
            remaining.append(row)
            continue
        status = receipt["status"]
        if status == 200:
            continue
        if status is not None and status < 500:
            dead.append(row)
            continue
        row["attempt"] += 1
        row["next"] = now + 2 ** row["attempt"]
        remaining.append(row)
    return remaining, dead
