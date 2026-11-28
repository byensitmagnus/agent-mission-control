def _round_half_away(numerator, denominator):
    """Round numerator / denominator to the nearest integer, away from zero."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")

    sign = -1 if numerator < 0 else 1
    absolute = abs(numerator)
    quotient, remainder = divmod(absolute, denominator)
    if remainder * 2 >= denominator:
        quotient += 1
    return sign * quotient


def margin(lines):
    total_net = 0
    total_cost = 0

    for row in lines:
        denominator = 10000 + row["vat_bps"]
        revenue_numerator = row["gross"] * row["qty"] * 10000
        line_net = _round_half_away(revenue_numerator, denominator)
        total_net += line_net
        total_cost += row["cost"] * row["qty"]

    profit = total_net - total_cost
    if total_net == 0:
        margin_bps = None
    else:
        ratio_numerator = 10000 * profit
        ratio_denominator = total_net
        if ratio_denominator < 0:
            ratio_numerator = -ratio_numerator
            ratio_denominator = -ratio_denominator
        margin_bps = _round_half_away(ratio_numerator, ratio_denominator)

    return {"net": total_net, "profit": profit, "margin_bps": margin_bps}
