# Coin tracker

Updated 2026-12-31 01:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20704 (each once, at first sight)
- Scam filter: 14132 pass, 6572 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5352 | 5342 | -18% | -11% | 5312 | -31% | -41% | 5218 | -35% | -58% | 23% of 5342 | +17930% |
| soltracker | 14447 | 14414 | -20% | -51% | 14327 | -34% | -60% | 14020 | -37% | -64% | 16% of 14421 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20704 | 20657 | -19% | -44% | 20544 | -32% | -58% | 20147 | -36% | -63% | 18% of 20668 | +4708% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6572 | 6561 | -15% | -41% | 6530 | -40% | -60% | 6393 | -43% | -65% | 23% of 6565 | +14048% |
| pass | 14132 | 14096 | -20% | -44% | 14014 | -29% | -56% | 13754 | -33% | -62% | 16% of 14103 | +355% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16104 | 16066 | -21% | -51% | 15972 | -35% | -60% | 15640 | -38% | -65% | 17% of 16074 | +98% |
| yes | 4600 | 4591 | -11% | -2% | 4572 | -24% | -12% | 4507 | -28% | -21% | 25% of 4594 | +20816% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15326 | 15289 | -19% | -48% | 15206 | -33% | -58% | 14903 | -36% | -63% | 17% of 15300 | +99% |
| yes | 5352 | 5342 | -18% | -11% | 5312 | -31% | -41% | 5218 | -35% | -58% | 23% of 5342 | +17930% |
