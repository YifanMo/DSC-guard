# Non-Seed Case-Style Expanded Evidence

This report expands the 34 non-seed RQ5 finding candidates to the same semantic-record style used by the six labelled case traces. It does not count every raw receipt log.

## Summary

- Candidate-level findings: `34`
- Tx-level unique evidence transactions: `91`
- Semantic-log-level records: `262`
- Seed cases excluded: yes

## Candidate-Level Counts

| Finding class | Candidates |
|---|---:|
| `R1_feed_binding_mismatch` | 20 |
| `R2_price_composition_lookalike` | 9 |
| `R3_near_min_freshness_risk` | 5 |

## Semantic-Log-Level Counts

| Finding class | Semantic records |
|---|---:|
| `R1_feed_binding_mismatch` | 50 |
| `R2_price_composition_lookalike` | 169 |
| `R3_near_min_freshness_risk` | 43 |

## Event-Type Breakdown

| Event type | Records |
|---|---:|
| `DOWNSTREAM_BORROW` | 37 |
| `DOWNSTREAM_LIQUIDATE` | 1 |
| `LENDING_BORROW` | 2 |
| `LENDING_DEPOSIT` | 6 |
| `LENDING_MARKET_ENTERED` | 3 |
| `LENDING_MINT` | 19 |
| `NEAR_MIN_ORACLE_UPDATE` | 5 |
| `ORACLE_BINDING_BOUNDARY` | 20 |
| `TRACE_FORMULA_MATCH` | 163 |
| `WRAPPER_OR_RATE_TERM_REQUIRED` | 6 |

## Paper Interpretation

The six labelled incidents contain 470 semantic records under the RQ2 log-level denominator. The non-seed RQ5 set contains 34 finding candidates expanded to case-style semantic evidence records. The number is not intended to match 470; it makes the counting unit comparable by separating candidate-level, transaction-level, and semantic-log-level evidence.
