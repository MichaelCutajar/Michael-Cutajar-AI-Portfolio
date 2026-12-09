# CrazyGames Scout — Schema, Scoring & Stress Ranking

## Inspected 11-Table SQLite Schema (`src/crazygames_scout/db.py`)

| Table Group | Tables | Integrity & Governance Role |
| :--- | :--- | :--- |
| **Source & Monitor (4)** | `evidence`, `platform_observations`, `signal_snapshots`, `scan_checkpoints` | Tracks source authority, evidence tier, and confidence; `signal_snapshots.evidence_id` references `evidence.id`; checkpoints key on source and query. |
| **Search & Council (3)** | `search_plans`, `council_runs`, `council_role_outputs` | Persists search-plan confirmation tokens and freezes role outputs per `council_run_id`. |
| **Evaluation & Rank (4)** | `claim_audits`, `decisions`, `portfolio_runs`, `game_metrics` | Partial unique indexes guard validated submission hashes and council runs; portfolio ranking consumes validated decisions only. |

## Scoring & Stress Equations (Code-Anchored)

### `M11` — Confidence-Damped Opportunity Score (`scoring.py` L14–85)
Six 0–5 features carry weights `(20, 20, 20, 15, 15, 10)` summing to `100`, while five evidentiary trust checks produce confidence `c ∈ [0, 1]`:

```
S = ( sum_j round(w_j * x_j / 5, 2) ) * (0.5 + 0.5 * c)
```

- Low confidence halves raw score rather than extrapolating. Hard disqualifiers and minimum independent-signal rules override numeric bands.
- **Limitation:** Structured decision aid only; no proprietary platform algorithm or commercial outcome guarantee is inferred.

### `M15` — Stress-Tested Portfolio Ranking (`reasoning.py` L630–715)
Base ranking sums decision quality (35), evidence (15), test-plan learning (20), reusable outputs (10), speed (10), deadline fit (5), and durability (5) minus risk. Stress mode removes reuse, lengthens hours/days, shortens trend half-life, and flags any candidate whose score drops by **> 15 points** (`R_base - R_stress > 15`) for estimate verification.
