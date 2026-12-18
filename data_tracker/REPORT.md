# Coin tracker

Updated 2026-12-18 16:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13215 (each once, at first sight)
- Scam filter: 9395 pass, 3820 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3854 | 3849 | -16% | -3% | 3837 | -27% | -15% | 3729 | -31% | -24% | 19% of 3849 | +23802% |
| soltracker | 8361 | 8318 | -19% | -51% | 8228 | -30% | -61% | 7826 | -36% | -65% | 16% of 8325 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13215 | 13163 | -17% | -38% | 13061 | -29% | -56% | 12557 | -34% | -61% | 18% of 13174 | +7063% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3820 | 3809 | -12% | -29% | 3766 | -39% | -60% | 3620 | -41% | -65% | 23% of 3813 | +24278% |
| pass | 9395 | 9354 | -19% | -40% | 9295 | -25% | -55% | 8937 | -31% | -60% | 16% of 9361 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9629 | 9582 | -20% | -51% | 9485 | -32% | -61% | 9059 | -37% | -65% | 17% of 9590 | +102% |
| yes | 3586 | 3581 | -9% | -1% | 3576 | -22% | -6% | 3498 | -26% | -12% | 22% of 3584 | +25531% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9335 | 9288 | -18% | -48% | 9198 | -30% | -59% | 8802 | -36% | -63% | 18% of 9299 | +102% |
| yes | 3854 | 3849 | -16% | -3% | 3837 | -27% | -15% | 3729 | -31% | -24% | 19% of 3849 | +23802% |
