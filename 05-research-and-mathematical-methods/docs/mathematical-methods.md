# Code-Anchored Mathematical Methods (`M01–M15` Summary)

All equations below describe archived code paths verified against source files. No projected returns or live funded trading claims are made.

| ID | Method | Core Formula / Rule | Key Limitation |
| :--- | :--- | :--- | :--- |
| `M01` | Book-depth walk & CLV | `p_bar = sum(b_i) / sum(b_i / p_i)`, `rho = sum(b_i) / B >= 0.999` | Snapshot depth omits queue position & latency |
| `M02` | Clipped vote weighting | Base clipped `[0.05, 2.5]`, size-adjusted `[0.03, 3.0]` | Sums observations; no 1-vote-per-cluster cap |
| `M03` | Weather bin probability | `p_j = clip_[0,1](F(u_j) - F(l_j))` (Normal / Student-t) | Small reconstructable cohorts |
| `M04` | Bernoulli KL & sizing | `D_KL(p‖q) = p log2(p/q) + (1-p) log2((1-p)/(1-q))` + quarter-Kelly | Paper-sizing model; sign checked separately |
| `M05` | Simplified Gaussian EMOS | Minimise mean `CRPS = sigma * [z(2*Phi(z)-1) + 2*phi(z) - 1/sqrt(pi)]` | All 6 city fits skipped (`0–2` resolved samples) |
| `M06` | Station latency filter | `Delta_T = T_max_so_far - T_current` | Daily highs can still rise after cooling |
| `M07` | Next-open bar equity | `E_t = E_{t-1}(1 - |Delta w_t| c_t)(1 + w_t r_t)` | `walk_forward` resets state across contiguous slices |
| `M08` | Online Markov states | `P_hat(j|i) = N_ij / sum_k N_ik` (`UP/FLAT/DOWN`) | Recorded `0` trades (`~38%` max < `42%` floor) |
| `M09` | Delayed paired stress | `c_set = p_Up + p_Dn + 2*c_leg`, `h = sim_fills / signals` | Top-ask fallback when depth missing |
| `M10` | VWAP vs executable gap | `VWAP = sum(p_i q_i)/sum(q_i)` vs `g_net = 1 - p_yes - p_no - f - s` | VWAP quarantined as diagnostic only |
| `M11` | Scout opportunity score | `S = (sum round(w_j x_j / 5, 2)) * (0.5 + 0.5 c)` | Heuristic decision aid only |
| `M12` | Ordinal RPS & permutations | `RPS = 0.5 * sum((cum_p - 1[y<=k])^2)`, `756,756` permutations | Archived verdict: `INVALID_BENCHMARK` |
| `M13` | Deterministic trade key | `tx_id | lower(wallet) | asset | UPPER(side) | int(ts)` | Fallback uses raw price/size strings |
| `M14` | Shadow launch proxy | Weighted normalised conversion/playtime/retention/load/size | Local proxy, not platform acceptance probability |
| `M15` | Stress rank sensitivity | Flag candidate for verification if `R_base - R_stress > 15` | Does not establish commercial demand |
