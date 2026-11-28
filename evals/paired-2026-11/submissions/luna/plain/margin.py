def _round_ratio_away_from_zero(numerator, denominator):
    """Round a rational number to an integer, with ties away from zero."""
    if numerator == 0:
        return 0

    sign = 1 if numerator > 0 else -1
    numerator = abs(numerator)
    return sign * ((2 * numerator + denominator) // (2 * denominator))


def margin(lines):
    net = 0
    net_cost = 0

    for row in lines:
        vat_denominator = 10000 + row["vat_bps"]
        gross_with_quantity = row["gross"] * row["qty"]
        net += _round_ratio_away_from_zero(
            gross_with_quantity * 10000, vat_denominator
        )
        net_cost += row["cost"] * row["qty"]

    profit = net - net_cost
    margin_bps = (
        None
        if net == 0
        else _round_ratio_away_from_zero(
            10000 * profit if net > 0 else -10000 * profit,
            abs(net),
        )
    )
    return {"net": net, "profit": profit, "margin_bps": margin_bps}
