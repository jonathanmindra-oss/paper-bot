# Coin tracker

Updated 2026-12-27 05:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18397 (each once, at first sight)
- Scam filter: 12674 pass, 5723 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4865 | 4862 | -18% | -8% | 4828 | -30% | -32% | 4747 | -34% | -47% | 22% of 4862 | +18935% |
| soltracker | 12595 | 12579 | -19% | -51% | 12478 | -33% | -60% | 12090 | -35% | -64% | 16% of 12586 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18397 | 18374 | -18% | -43% | 18242 | -31% | -57% | 17782 | -34% | -63% | 18% of 18385 | +5085% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5723 | 5714 | -14% | -39% | 5674 | -39% | -61% | 5515 | -41% | -65% | 23% of 5718 | +16154% |
| pass | 12674 | 12660 | -20% | -44% | 12568 | -28% | -56% | 12267 | -31% | -61% | 16% of 12667 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14134 | 14115 | -20% | -51% | 14004 | -34% | -61% | 13592 | -37% | -65% | 17% of 14123 | +102% |
| yes | 4263 | 4259 | -11% | -2% | 4238 | -23% | -9% | 4190 | -27% | -19% | 24% of 4262 | +21557% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13506 | 13486 | -18% | -49% | 13388 | -32% | -59% | 13009 | -35% | -63% | 17% of 13497 | +102% |
| yes | 4865 | 4862 | -18% | -8% | 4828 | -30% | -32% | 4747 | -34% | -47% | 22% of 4862 | +18935% |
