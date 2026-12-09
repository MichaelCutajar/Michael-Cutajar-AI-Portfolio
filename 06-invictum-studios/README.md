# 06 · Invictum Studios — Transferring AI Workflows to 3D Production

*Lasso a Dinosaur* (active independent Roblox vertical slice, not a published commercial release) demonstrates transferring the exact same **knowledge vault + MCP server + visual QA + automated benchmark** methodology into interactive 3D development.

> **Disclosure Boundary:** No unreleased Luau game source code, `.rbxl` place files, `.blend` masters, or unreleased biome concept art are published here. Only approved, non-sensitive visual comparisons and measured benchmark telemetry are included.

## Matched Human Art Direction & Automated QA
On 27 November 2026 (`H10`), my written critique flagged that an earlier Suncrest canopy had become *"too separated, too uniformly green"*, directing a matched Blender revision that reconnected canopy massing and introduced stepped highlight clusters:

![Matched 27 Nov Suncrest Before and After Blender Comparison](../assets/suncrest_before_after.png)

Automated Blender Geometry Nodes QA (`S01`, 4 Dec) independently caught **84 floating moss tufts and 5 z-fighting pairs** (left) and verified repair to **0 violations** (right) before export:

| Before Automated QA (`84` Floating Tufts + `5` Z-Fighting) | After Automated QA (`0` Violations) |
| :---: | :---: |
| ![S01 QA Before](../assets/s01_qa_before.png) | ![S01 QA After](../assets/s01_qa_after.png) |

## Measured Desktop Performance & Honest Hardware Limits

![Desktop Studio 0.748 Animation CPU Scaling and Suncrest 3-Tier LOD Budget](../assets/studio_perf_and_lod.png)

- **Desktop Studio 0.748 Benchmark:** Replacing per-part wind loops with frustum/distance-throttled `BulkMoveTo` reduced average Lua animation CPU cost at 200 trees from **`3.66 → 0.86 ms`** (**approximately `76.5%` reduction**, or `76.6%` / `4.28×` from precise `3.661 → 0.856 ms`; peak `8.21 → 1.54 ms`, `−79%` updated parts/frame).
- **Explicit Pending Gates:** Physical iOS/Android phone FPS, thermal throttling, touch ergonomics, and 4-player live published server soak tests remain **PENDING**.

## Deep Dive
- **[Performance Telemetry, LOD Budgets & QA Register](docs/performance-and-qa-benchmarks.md)**
