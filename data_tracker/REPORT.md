# Coin tracker

Updated 2026-12-31 01:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20700 (each once, at first sight)
- Scam filter: 14128 pass, 6572 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5348 | 5342 | -18% | -11% | 5307 | -31% | -41% | 5216 | -35% | -58% | 23% of 5342 | +17947% |
| soltracker | 14447 | 14414 | -20% | -51% | 14327 | -34% | -60% | 14005 | -37% | -64% | 16% of 14421 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20700 | 20657 | -19% | -44% | 20539 | -32% | -58% | 20130 | -36% | -63% | 18% of 20668 | +4710% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6572 | 6561 | -15% | -41% | 6527 | -40% | -60% | 6384 | -43% | -65% | 23% of 6565 | +14054% |
| pass | 14128 | 14096 | -20% | -44% | 14012 | -29% | -56% | 13746 | -33% | -62% | 16% of 14103 | +356% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16101 | 16066 | -21% | -51% | 15972 | -35% | -60% | 15626 | -38% | -65% | 17% of 16074 | +98% |
| yes | 4599 | 4591 | -11% | -2% | 4567 | -24% | -12% | 4504 | -28% | -21% | 25% of 4594 | +20839% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15326 | 15289 | -19% | -48% | 15206 | -33% | -58% | 14888 | -36% | -63% | 17% of 15300 | +99% |
| yes | 5348 | 5342 | -18% | -11% | 5307 | -31% | -41% | 5216 | -35% | -58% | 23% of 5342 | +17947% |
