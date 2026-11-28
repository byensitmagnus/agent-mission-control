# Compute a weekly margin from mixed VAT lines

Repair `margin(lines)` in `solution.py`. Each line is a mapping containing these integers: `gross` (VAT-inclusive unit sales price in minor currency units), `cost` (VAT-exclusive unit cost, same currency), `qty` (signed integer units, negative for returns), and `vat_bps` (nonnegative VAT rate in basis points, e.g. 2500 means 25%). Fields besides these four are metadata and must be ignored. Preserve input order and contents.

- For each line, multiply the gross unit price by signed quantity, then remove VAT using the line's rate and round the line net revenue to the nearest minor unit. Round exact halves away from zero. Sum the rounded line amounts. Use exact arithmetic even for integer amounts above the binary64 exact-integer range.
- Sum signed net cost as `cost * qty`. Profit is total net revenue minus total net cost. Compute margin in basis points from the two aggregates: `10000 * profit / total_net_revenue`, rounded to an integer with the same half-away rule. The ratio remains defined for negative revenue. With zero total net revenue, return `None` for the ratio.
- Return exactly `{"net": int, "profit": int, "margin_bps": int | None}`. An empty week has zero net and zero profit.

Use Python 3.11 and its standard library.
