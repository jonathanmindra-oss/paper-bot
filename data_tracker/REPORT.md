# Coin tracker

Updated 2026-12-31 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20717 (each once, at first sight)
- Scam filter: 14140 pass, 6577 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5353 | 5344 | -18% | -12% | 5312 | -31% | -41% | 5218 | -35% | -58% | 23% of 5344 | +17930% |
| soltracker | 14459 | 14428 | -20% | -51% | 14327 | -34% | -60% | 14020 | -37% | -64% | 16% of 14435 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20717 | 20673 | -19% | -44% | 20544 | -32% | -58% | 20147 | -36% | -63% | 18% of 20684 | +4708% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6577 | 6561 | -15% | -41% | 6530 | -40% | -60% | 6393 | -43% | -65% | 23% of 6565 | +14048% |
| pass | 14140 | 14112 | -20% | -44% | 14014 | -29% | -56% | 13754 | -33% | -62% | 16% of 14119 | +355% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16116 | 16081 | -21% | -51% | 15972 | -35% | -60% | 15640 | -38% | -65% | 17% of 16089 | +98% |
| yes | 4601 | 4592 | -11% | -2% | 4572 | -24% | -12% | 4507 | -28% | -21% | 25% of 4595 | +20816% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15338 | 15303 | -19% | -48% | 15206 | -33% | -58% | 14903 | -36% | -63% | 17% of 15314 | +99% |
| yes | 5353 | 5344 | -18% | -12% | 5312 | -31% | -41% | 5218 | -35% | -58% | 23% of 5344 | +17930% |
