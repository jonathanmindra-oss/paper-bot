# Coin tracker

Updated 2026-12-15 06:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11112 (each once, at first sight)
- Scam filter: 8019 pass, 3093 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3452 | 3444 | -14% | -2% | 3424 | -24% | -10% | 3326 | -28% | -18% | 18% of 3444 | +26663% |
| soltracker | 6641 | 6623 | -19% | -51% | 6522 | -31% | -61% | 6130 | -36% | -65% | 16% of 6627 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11112 | 11083 | -16% | -33% | 10962 | -29% | -54% | 10475 | -33% | -60% | 18% of 11091 | +8396% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3093 | 3081 | -11% | -17% | 3039 | -37% | -57% | 2856 | -39% | -63% | 23% of 3082 | +30067% |
| pass | 8019 | 8002 | -18% | -37% | 7923 | -25% | -54% | 7619 | -31% | -59% | 16% of 8009 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7804 | 7782 | -20% | -51% | 7680 | -32% | -61% | 7264 | -37% | -65% | 17% of 7787 | +101% |
| yes | 3308 | 3301 | -8% | -1% | 3282 | -20% | -5% | 3211 | -24% | -11% | 21% of 3304 | +27811% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7634 | 7613 | -17% | -46% | 7512 | -30% | -58% | 7123 | -35% | -63% | 19% of 7621 | +100% |
| yes | 3452 | 3444 | -14% | -2% | 3424 | -24% | -10% | 3326 | -28% | -18% | 18% of 3444 | +26663% |
