# Coin tracker

Updated 2026-12-22 13:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15433 (each once, at first sight)
- Scam filter: 10824 pass, 4609 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4269 | 4266 | -17% | -5% | 4251 | -28% | -20% | 4141 | -32% | -33% | 20% of 4266 | +21493% |
| soltracker | 10194 | 10170 | -18% | -51% | 10081 | -31% | -60% | 9671 | -33% | -64% | 15% of 10177 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15433 | 15402 | -17% | -40% | 15300 | -29% | -56% | 14791 | -32% | -62% | 18% of 15413 | +6046% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4609 | 4596 | -12% | -33% | 4566 | -37% | -60% | 4395 | -38% | -65% | 23% of 4600 | +20049% |
| pass | 10824 | 10806 | -19% | -42% | 10734 | -26% | -55% | 10396 | -30% | -60% | 16% of 10813 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11573 | 11547 | -19% | -51% | 11455 | -32% | -61% | 11017 | -34% | -65% | 17% of 11555 | +104% |
| yes | 3860 | 3855 | -10% | -1% | 3845 | -22% | -7% | 3774 | -26% | -14% | 23% of 3858 | +23750% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11138 | 11110 | -17% | -48% | 11023 | -30% | -59% | 10624 | -32% | -63% | 17% of 11121 | +104% |
| yes | 4269 | 4266 | -17% | -5% | 4251 | -28% | -20% | 4141 | -32% | -33% | 20% of 4266 | +21493% |
