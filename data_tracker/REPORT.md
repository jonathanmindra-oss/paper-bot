# Coin tracker

Updated 2026-12-26 07:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17824 (each once, at first sight)
- Scam filter: 12296 pass, 5528 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4756 | 4751 | -17% | -7% | 4725 | -30% | -30% | 4636 | -34% | -44% | 21% of 4751 | +19346% |
| soltracker | 12119 | 12094 | -18% | -51% | 12019 | -32% | -60% | 11662 | -34% | -64% | 16% of 12101 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17824 | 17790 | -17% | -43% | 17690 | -31% | -57% | 17250 | -34% | -62% | 18% of 17801 | +5242% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5528 | 5519 | -13% | -38% | 5477 | -39% | -61% | 5321 | -40% | -65% | 23% of 5523 | +16731% |
| pass | 12296 | 12271 | -19% | -44% | 12213 | -27% | -56% | 11929 | -31% | -61% | 16% of 12278 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13624 | 13597 | -19% | -51% | 13516 | -33% | -61% | 13136 | -36% | -65% | 17% of 13605 | +103% |
| yes | 4200 | 4193 | -10% | -2% | 4174 | -23% | -9% | 4114 | -27% | -18% | 23% of 4196 | +21886% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13042 | 13013 | -17% | -49% | 12939 | -31% | -59% | 12588 | -34% | -63% | 17% of 13024 | +103% |
| yes | 4756 | 4751 | -17% | -7% | 4725 | -30% | -30% | 4636 | -34% | -44% | 21% of 4751 | +19346% |
