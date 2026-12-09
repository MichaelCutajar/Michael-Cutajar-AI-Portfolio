# Experimental Validation & Negative Results

## 1. BTC TradingLab — Captured Books vs Synthetic Fixture
- **19 Jun Captured Books (Real Market Snapshots):** `1 / 91` simulated fills (5m, `1.1%`) and `0 / 33` (15m, `0.0%`) under `30s` delay, `25` shares/leg, `35%` visible-depth haircut, `0.005`/leg extra cost, and `0.995` cost ceiling → **`STRESS_FAIL`**.
- **23 Jun Temp Fixture (Code-Path Logic Check):** `60 / 60` (5m, `100%`) and `0` signals (15m). Retained strictly separated from captured market data so synthetic unit verification is never confused with real liquidity.

## 2. Weather EMOS Sample Floor (`V37`)
- Archived resolved sample counts per city were `NYC: 2`, `London: 2`, `Miami: 2`, `Atlanta: 2`, `Chicago: 1`, `Dallas: 0`.
- All **6 city-level EMOS fits were skipped** rather than overfitting tiny samples.
- *Provenance note:* Historical June notes mention `17` and `31` green weather tests without preserved raw console logs (`REPORTED`); the recovered weather test file contains `29` test definitions.

## 3. VWAP Diagnostic Quarantine (`R09` / `R18`)
- Multi-role council review rejected using historical executed VWAP for executable spread gating, preserving contemporaneous ask books (`M10`) and catching unequal share sizing in the paper execution path.
