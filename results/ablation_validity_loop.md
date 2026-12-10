# Ablation Validity Loop

This report compares DSC-Guard with component-removal variants on both the labelled dataset and the large-scale dataset.
The variants are methodological ablations, not tuned thresholds; labels and finding sets are unchanged.

- Incident semantic logs: `470`
- Labelled incident logs: `431`
- Benign logs: `10000`
- Large-scale candidate rows: `3712`
- Large-scale final failure sites: `34`
- Large-scale semantic logs: `62977`

## Variant Metrics

| Variant | Labelled incidents detected | Incident logs retained | Benign logs filtered | Large-scale reports | Large-scale semantic logs |
|---|---:|---:|---:|---:|---:|
| Full DSC-Guard | `6/6` (100.00%) | `431/470` (91.70%) | `9651/10000` (96.51%) | `34/34` (100.00%) | `62,977/62,977` (100.00%) |
| w/o source-to-log role binding | `0/6` (0.00%) | `470/470` (100.00%) | `359/10000` (3.59%) | `0/34` (0.00%) | `0/62,977` (0.00%) |
| w/o evidence closure | `0/6` (0.00%) | `6/470` (1.28%) | `0/10000` (0.00%) | `0/34` (0.00%) | `0/62,977` (0.00%) |
| w/o source/trace verification | `6/6` (100.00%) | `431/470` (91.70%) | `9651/10000` (96.51%) | `0/34` (0.00%) | `62,977/62,977` (100.00%) |
| w/o temporal order and actor path | `0/6` (0.00%) | `291/470` (61.91%) | `0/10000` (0.00%) | `0/34` (0.00%) | `62,977/62,977` (100.00%) |
| w/o category constraints | `0/6` (0.00%) | `470/470` (100.00%) | `0/10000` (0.00%) | `0/34` (0.00%) | `62,977/62,977` (100.00%) |

## Interpretation

- Removing source-to-log role binding preserves event shapes but removes the asset/feed/market roles needed for source-backed detection.
- Removing evidence closure inflates the large-scale surface back to the oracle-log level because a single oracle log is not enough to prove downstream lending consumption.
- Removing source/trace verification keeps the same candidate rows but cannot filter normal wrapper, scaling, or source-missing closures.
- Removing temporal order and actor-path agreement retains many compact bundles but loses the causal relation needed for a paper-facing failure site.

## Loop State

- Status: `completed_before_timeout`
- Runtime seconds: `0.00`
- Verification status: `passed`
