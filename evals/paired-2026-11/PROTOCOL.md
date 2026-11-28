# Paired coding replay protocol

One observation per cell: three Python repairs × two models (Luna with high reasoning effort and Haiku) × two methods (ordinary agent and AMC). Compare each model with itself on the same starter, task and host. The observation is the final submitted Python file. The primary outcome is whether **all four behavior groups** pass. The secondary outcome is the number of passing groups (0–4). A group passes only when every vector in it matches the expected result and preserves the inputs. Process feedback, wording, code length and the number of workers earn no points.

| Case | Source of the work pattern | What gets scored |
|---|---|---|
| `delivery` | A support logging service retried after a missing HTTP acknowledgement using stable event IDs. | Receipt classification, attempt identity and replay, retry time, exhaustion and ordering. |
| `slots` | A support booking widget offered local weekday half-hours with advance notice and a calendar horizon. | Timezone conversion, notice and horizon boundaries, business calendar, ordering and duplicate instants. |
| `margin` | A sales dashboard needed consistent VAT-exclusive margin across lines of business. | Aggregate margin, line-level rounding, signed ratios, exact integer arithmetic and zero revenue. |

These are synthetic reductions of three internal project notes. Function signatures, input data, literals and expected results were written for this experiment. The fixtures contain no production code or customer records.

Freeze this protocol, task texts, starters and scorer in Git before the first subject call. Supply each arm only its task text and starter as task materials. Keep scorer vectors, positive controls, sibling outputs and other arms' results outside the subject context. Record the AMC skill revision, model settings, permitted tools, review calls, order and retained submitted artifacts with the results. An AMC reviewer may help repair a candidate within its run. Do not expose scorer feedback or select a retry after scoring.

Report all 12 cells. A model that ran but delivered an incorrect solution fails the primary outcome. Record infrastructure failures or missing submissions separately with the reason, retain their place in the matrix, and exclude incomplete pairs from win/tie/loss comparisons. Report which side alone passed, both passed, or neither passed. Keep group scores visible even on failed artifacts. A single observation per arm and case supports descriptive comparisons on these fixtures. It gives no reliable population estimate, proof of repeatability, or savings estimate.

## Replay a submission

Python 3.11+ and the IANA database for `Europe/Copenhagen` are required. On systems without system timezone data, install the Python `tzdata` package. From the repository root:

```sh
python -B evals/paired-2026-11/score.py --self-check
python -B evals/paired-2026-11/score.py slots path/to/solution.py
```

The self-check must reject each broken starter and accept its positive control. The scorer returns JSON and exit 0 for a passing candidate or 1 for a failing candidate. It imports and runs Python from the supplied file, so use it on reviewed artifacts or in an isolated environment.
