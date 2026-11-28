from fractions import Fraction


def _round_half_away(value):
    """Round an exact Fraction to the nearest int, ties away from zero."""
    magnitude = abs(value)
    rounded = (2 * magnitude.numerator + magnitude.denominator) // (2 * magnitude.denominator)
    return -rounded if value < 0 else rounded


def margin(lines):
    net = 0
    cost_total = 0
    for row in lines:
        qty = row["qty"]
        gross_total = row["gross"] * qty
        # Remove VAT exactly: gross / (1 + rate), rate = vat_bps / 10000.
        line_net = _round_half_away(
            Fraction(gross_total * 10000, 10000 + row["vat_bps"]))
        net += line_net
        cost_total += row["cost"] * qty
    profit = net - cost_total
    if net == 0:
        ratio_bps = None
    else:
        ratio_bps = _round_half_away(Fraction(10000 * profit, net))
    return {"net": net, "profit": profit, "margin_bps": ratio_bps}
