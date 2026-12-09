# Invictum Studios — Performance Benchmarks & Verification Boundaries

## 1. Controlled Desktop Studio 0.748 Benchmark (`Performance_Lab_v1_Telemetry.json`)
- **Hardware:** Desktop workstation (`i7-12700H` / `RTX 4060`), 20 automated benchmark scenarios up to 200 animated trees.
- **Average Lua Animation CPU (200 trees):** `3.661 ms → 0.856 ms` (**`76.62%` exact / `~76.5%` rounded `3.66 → 0.86 ms` reduction**; `4.28×` reduction factor).
- **Peak Lua Animation CPU (200 trees):** `8.21 ms → 1.54 ms` (`81.24%` reduction; `5.33×` factor).
- **Updated Parts/Frame (200 trees):** `800 → 168` (`−79%`).
- **Exclusion:** Raw unfocused Studio viewport FPS was intentionally excluded due to OS background frame throttling.

## 2. Suncrest 3-Tier LOD Budget
- **Hero Master (`< 18 studs`):** `32,228` triangles
- **Gameplay Tier 1 (`~70 studs`):** `6,488` triangles (`−79.9%`)
- **Horizon Tier 2 (`> 165 studs`):** `4,098` triangles (`−87.3%`)
- **Physics Hull:** `12`-triangle Box collision

## 3. Open Pre-Launch Gates (Not Claimed Verified)
- Physical iOS / Android device profiling (`>= 30 / 60 FPS` targets), RAM ceilings, and touch controls remain **PENDING**.
- Live 4-player published server soak testing and economy tuning remain **PENDING**.
- Held-out Phase 11 organic creature exam (*Tidecrest Plesiosaur*) remains logged `FAILED`.
