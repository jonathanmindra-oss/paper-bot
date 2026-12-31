# Coin tracker

Updated 2026-12-31 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21116 (each once, at first sight)
- Scam filter: 14410 pass, 6706 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5450 | 5442 | -19% | -12% | 5410 | -32% | -43% | 5316 | -35% | -59% | 23% of 5442 | +17607% |
| soltracker | 14765 | 14742 | -19% | -50% | 14662 | -33% | -59% | 14351 | -37% | -64% | 15% of 14749 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21116 | 21081 | -18% | -44% | 20970 | -32% | -58% | 20571 | -36% | -63% | 18% of 21092 | +4615% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6706 | 6697 | -15% | -41% | 6667 | -40% | -60% | 6539 | -43% | -65% | 23% of 6701 | +13761% |
| pass | 14410 | 14384 | -20% | -44% | 14303 | -28% | -56% | 14032 | -33% | -62% | 16% of 14391 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16442 | 16417 | -20% | -51% | 16328 | -34% | -60% | 15997 | -38% | -65% | 17% of 16425 | +99% |
| yes | 4674 | 4664 | -11% | -2% | 4642 | -24% | -12% | 4574 | -27% | -22% | 25% of 4667 | +20503% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15640 | 15613 | -18% | -48% | 15534 | -32% | -58% | 15229 | -36% | -63% | 17% of 15624 | +99% |
| yes | 5450 | 5442 | -19% | -12% | 5410 | -32% | -43% | 5316 | -35% | -59% | 23% of 5442 | +17607% |
