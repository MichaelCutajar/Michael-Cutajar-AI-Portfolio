# Wallet Hunter — Cohort Diagnostics & Code-Anchored Math (`M01`, `M02`)

## Key Diagnostic Findings (`n = 132` Deeply Supported Cohort)
- **Rank Correlation Structure:** Activity correlates strongly with copyable buys (`ρ = 0.84`) and CLV observation depth correlates with shadow count (`ρ = 0.76`), whereas raw recent trade count shows near-zero rank correlation with shadow CLV (`ρ = 0.04`).
- **Scope:** Descriptive conditional association on `132` complete rows (`≥5` CLV & `≥5` open/closed shadows); no statistical significance tests or wallet-identity clustering claimed.

## Code-Anchored Formulas & Audit Correction
- **`M01` Order-Book Depth Walk:** Walks sorted visible ask levels `(p_i, q_i)` up to target notional `B`, requiring fill ratio `ρ = sum(b_i) / B >= 0.999`. Snapshot fills omit queue priority, latency, and hidden liquidity.
- **`M02` Clipped Vote Weight (`[0.05, 2.5]` base, `[0.03, 3.0]` size-adjusted):** Combines wallet score, state multiplier, speciality/CLV/shadow bonuses, and slippage/bot penalties.
- **Explicit Source-Code Audit Correction:** Direct code inspection established that vote aggregation sums all qualifying vote observations (`W - O`) and counts unique clusters separately—it does **not** enforce one-vote-per-cluster normalisation or mathematically prove wallet independence.
