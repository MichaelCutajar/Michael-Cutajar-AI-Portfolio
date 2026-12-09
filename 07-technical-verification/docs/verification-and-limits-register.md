# Detailed Verification & Limitations Register

1. **Non-Funnel Database Accounting:** Wallet Hunter's nine SQLite tables store distinct grains (`trades` = events; `wallets` = unique addresses; `scores` = scored entities). Row counts are never summed across tables or presented as a sequential conversion funnel.
2. **No Interpolation Across Logging Gaps:** `V31` preserves the genuine July unlogged interval in `wallet_hunter_run.log` rather than drawing a synthetic connecting line.
3. **2D vs 3D Print Discipline (`KR-018`):** Flat exact-bin 2D heatmaps are prioritised for static reading accuracy, with rotatable WebGL 3D surfaces provided as interactive companions in `docs/charts/`.
4. **Zero Local AI Models:** Both production knowledge vaults and the public `demo_vault.py` operate strictly on Python stdlib + SQLite FTS5 BM25 with zero local embedding or LLM weights.
5. **Skill Testing Honesty:** Across `39` documented specialist skills (`27` Invictum + `12` Editorial Design), `17` imported S01 skills remain audited-pending-practical-test and are never counted as practically verified.
