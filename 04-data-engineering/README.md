# 04 · Data Engineering (Wallet Hunter)

## Engineering Problem & Human Direction
Rather than trusting promotional copy-trading wallet lists, I directed an independent local ingestion system (`H01–H02`, 6 Jun 2026) targeting `100k+` observed wallets with order-book depth walks, Closing-Line-Value (CLV) tracking, and shadow-follow simulations. Codex implemented the Python ingestion pipeline, 9-table SQLite WAL store, and retrospective read-only verification scripts.

![Wallet Hunter Observed Ingestion Growth and 9-Table July SQLite WAL Coverage](../assets/wallet_growth_coverage.png)

## Verified Scale vs Evidence Depth (Non-Funnel Separation)
- **Two Separate Dated Checkpoints:**
  - **11 Jun 2026 (`17:42 UTC`, dated SQL receipt):** `512,906` trades · `100,902` wallets · `303` shadow rows · **`0` review-ready wallets** qualified.
  - **23 Jul 2026 (`DB + WAL` read-only recount, `REPRODUCED`):** `6,139,322` rows in `trades` · `390,553` in `wallets` · `213,137` in `clv_observations` · `198,842` in `orderbook_snapshots` · `141,750` in `scores` · `70,106` in `shadow_trades`.
- **Why Collection Scale ≠ Signal Quality:** Auditing all `141,750` scored wallet rows exposed extreme evidence sparsity—**`132,077` rows (`93.2%`)** had zero recorded CLV observations, leaving only **`132` deeply supported rows (`0.09%`)** with `≥ 5` CLV observations and `≥ 5` open/closed shadows.

![Wallet Hunter CLV Observation Depth and 7-Variable Spearman Matrix](../assets/wallet_clv_and_corr.png)

## Deeper Documentation & Interactive Charts
- **[Sanitised 9-Table SQLite Schema & Deterministic Key Policy (`M13`)](docs/wallet-hunter-schema.sql)**
- **[Cohort Diagnostics, Execution Formulas (`M01`, `M02`) & Audit Correction](docs/cohort-diagnostics.md)**
- Interactive Plotly charts: [`V31 Growth & Coverage`](../docs/charts/v31-wallet-coverage.html) · [`V32 Spearman Matrix`](../docs/charts/v32-wallet-correlation.html) · [`V33 CLV Depth`](../docs/charts/v33-wallet-distribution.html)
