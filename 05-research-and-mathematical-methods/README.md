# 05 · Research Provenance & Mathematical Validation

## Research Office — Separating Claims from Implementation
On 13 July 2026 (`H06`), I enforced a strict research-only quarantine (*"just do the info for now then I decide if I want to use it or not"*). All **25 primary-source PDF claim packets** matched their archived SHA-256 digests (`25/25`): `2` supported (including `1` negative finding), `6` plausible, `9` disputed, `1` failed, `7` not transferable, and **`0` cleared for live implementation**.

![Research Office Provenance Network and 25-PDF Dispositions](../assets/research_provenance_audit.png)

## BTC TradingLab — Empirical Quote Surface & Stress Rejection
Across **`13,336` eligible 5-minute BTC quote observations** (`18–23 Jun 2026 UTC`), `37` of `38` supported bins sat at a **`−1.00¢` median gross gap** before fees and slippage (`1` bin at `−0.55¢`; `10` sparse cells marked `n < 20` with zero smoothing). Under delayed two-leg book-walk stress testing (`M09`), real captured market books failed (`1/91` 5m, `0/33` 15m → `STRESS_FAIL`), kept strictly separated from a later synthetic code-path fixture (`60/60` 5m logic check).

![BTC Empirical 2D Quote Heatmap and TradingLab Delayed Stress Rejection](../assets/btc_surface_and_stress.png)

## Deeper Documentation & Interactive Charts
- **[Code-Anchored Mathematical Methods (`M01–M15`)](docs/mathematical-methods.md)**
- **[Experimental Validation, Weather EMOS Coverage & Honest Limits](docs/experimental-validation.md)**
- Interactive Plotly charts: [`V34 3D BTC Surface`](../docs/charts/v34-btc-surface.html) · [`V34b 2D Flat Companion`](../docs/charts/v34b-btc-surface-flat.html) · [`V35 Window Playback`](../docs/charts/v35-btc-playback.html) · [`V36 Stress Comparison`](../docs/charts/v36-tradinglab-validation.html) · [`V37 Weather Coverage`](../docs/charts/v37-forecast-coverage.html) · [`V38 Provenance Network`](../docs/charts/v38-research-provenance.html)
