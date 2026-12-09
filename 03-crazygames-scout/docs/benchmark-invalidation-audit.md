# CrazyGames Scout — Pre-Cutoff Benchmark Audit (`M12`)

## Independently Reproduced Arithmetic (`js13k_2023_proxy_v1`)
Joining the committed `outcomes.json`, `predictions.json`, and `predictions-metadata-only.json` files across all `15` balanced ordinal cases (`weak`, `middle`, `breakout` — 5 per class) reproduced the archived mean Ranked Probability Score to six decimals:

- **Main Predictor:** `0.148040`
- **Metadata-Only Baseline:** `0.222222`
- **Uniform Baseline:** `0.222222`
- **Exact Permutation Null:** `C(15, 5) * C(10, 5) = 756,756` exact label assignments enumerated in `benchmarking.py`.

## Why the Committed Verdict Ruled `INVALID_BENCHMARK`
1. **Asymmetric control model:** Main predictor and ID-rename control used different models.
2. **Unregistered thresholds:** Control pass criteria were not pre-registered before outcome inspection.
3. **Incomplete pre-cutoff lineage:** Archival chronology could not guarantee zero post-release information leakage.
4. **Local-only seal:** No independent external timestamp anchored predictions prior to outcome lookup.

**Takeaway:** Retaining the invalid verdict publicly demonstrates disciplined QA over cherry-picked model benchmarks.
