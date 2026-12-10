# Benign Stratified Evaluation

This report expands the benign evaluation denominator so the main detection result is not presented as an unexplained perfect score.

## Overall

- Materialized benign rows: `10000`
- Labelled benign rows used for confirmed FP denominator: `9651` (`96.51%`)
- Unknown rows excluded from FP denominator: `349` (`3.49%`)
- Confirmed attack FP: `0/9651` (`0.00%`)

A row is counted as labelled benign only after local materialization, replay, and artifact inspection do not produce a replayable oracle-consumption constraint violation. Unknown rows are retained in the dataset but not used as true negatives.

## By Case

| Case | Total | Labelled benign | Unknown | Labelled rate |
|---|---:|---:|---:|---:|
| `blizz_luna` | 1623 | 1623 | 0 | 100.00% |
| `blueberry_faulty_oracle` | 34 | 1 | 33 | 2.94% |
| `moonwell_cbeth` | 2896 | 2580 | 316 | 89.09% |
| `moonwell_wrseth` | 636 | 636 | 0 | 100.00% |
| `ploutos` | 60 | 60 | 0 | 100.00% |
| `venus_luna` | 4751 | 4751 | 0 | 100.00% |

## By Benign Stratum

| Stratum | Total | Labelled benign | Unknown | Labelled rate |
|---|---:|---:|---:|---:|
| `case_topic` | 3626 | 3277 | 349 | 90.38% |
| `same_oracle` | 6374 | 6374 | 0 | 100.00% |

## By Failure Class

| Failure class | Total | Labelled benign | Unknown | Labelled rate |
|---|---:|---:|---:|---:|
| `feed_binding_failure` | 60 | 60 | 0 | 100.00% |
| `freshness_handling_failure` | 6374 | 6374 | 0 | 100.00% |
| `price_composition_failure` | 2896 | 2580 | 316 | 89.09% |
| `price_semantics_mismatch` | 670 | 637 | 33 | 95.07% |

## By Scope Class

| Scope class | Total | Labelled benign | Unknown | Labelled rate |
|---|---:|---:|---:|---:|
| `S1` | 6374 | 6374 | 0 | 100.00% |
| `S2` | 64 | 61 | 3 | 95.31% |
| `S3` | 667 | 637 | 30 | 95.50% |
| `S4` | 2895 | 2579 | 316 | 89.08% |

## Unknown Rows

| Reason | Count | Case distribution | Scope distribution |
|---|---:|---|---|
| `generic_oracle_scope_log_not_bound_to_replay_semantics` | 33 | `{'blueberry_faulty_oracle': 33}` | `{'S2': 3, 'S3': 30}` |
| `generic_oracle_scope_log_without_source_or_abi` | 316 | `{'moonwell_cbeth': 316}` | `{'S4': 316}` |

Unknown rows are not failures of the detector. They are materialized oracle-scope logs for which the local evidence bundle was insufficient to prove a labelled benign result. The dominant cause is generic governance/oracle-scope logs that are not bound to a replayable protocol state transition.

## Paper Wording

Recommended wording:

> On six historical EVM lending oracle-consumption failures, DSC-Guard replayed all 285 impact transactions and localized all 55 known actors. On 9,651 labelled hard-benign samples that share oracle, contract, topic, or log-shape characteristics with the incidents, it produced no confirmed replayable attack false positives. We excluded 349 samples as insufficiently verifiable.
