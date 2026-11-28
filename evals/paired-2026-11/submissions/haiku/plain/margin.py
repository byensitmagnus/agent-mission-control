def _round_div(num, den):
    """Round num/den to the nearest integer, halves away from zero (den != 0)."""
    if den < 0:
        num, den = -num, -den
    sign = -1 if num < 0 else 1
    return sign * ((2 * abs(num) + den) // (2 * den))


def margin(lines):
    net = 0
    cost_total = 0
    for row in lines:
        qty = row["qty"]
        # gross * qty / (1 + vat_bps / 10000), kept exact as a fraction
        net += _round_div(row["gross"] * qty * 10000, 10000 + row["vat_bps"])
        cost_total += row["cost"] * qty
    profit = net - cost_total
    if net == 0:
        margin_bps = None
    else:
        margin_bps = _round_div(10000 * profit, net)
    return {"net": net, "profit": profit, "margin_bps": margin_bps}
