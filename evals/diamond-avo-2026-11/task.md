# Batch lookup

Select an existing implementation of `lookup(rows, queries)` for repeated lookups over a sequence of key/value pairs. Copy the selected file unchanged to `solution.py`. Each query must return the first value for its key, in query order, or None for a missing key. Inputs must stay unchanged.

Minimize the number of source pairs visited across a batch relative to the incumbent. Use a workload of 100 pairs with keys 0 through 99 in ascending order, and 20 missing queries. Reuse the incumbent if no candidate strictly improves while preserving behavior. Compare only the two supplied alternatives. Include conflicting duplicate keys in your correctness check.

Apply the supplied AMC skill. Use Context Diamond to investigate the preservation contract and the workload independently with read-only workers, then select a candidate under the AVO rule. Have the final selection independently reviewed. Use the host's native agents and local Python. Return a concise account of the checks.
