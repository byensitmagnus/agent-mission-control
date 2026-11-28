def margin(lines):
    net = 0
    profit = 0
    percentages = []
    for row in lines:
        unit_net = round(row["gross"] / (1 + row["vat_bps"] / 10000))
        net += row["qty"] * unit_net
        profit += row["qty"] * (unit_net - row["cost"])
        if unit_net:
            percentages.append((unit_net - row["cost"]) / unit_net)
    return {"net": net, "profit": profit,
            "margin_bps": round(10000 * sum(percentages) / len(percentages))
            if percentages else 0}
