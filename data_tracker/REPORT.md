# Coin tracker

Updated 2026-12-31 16:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21030 (each once, at first sight)
- Scam filter: 14346 pass, 6684 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5425 | 5418 | -18% | -12% | 5392 | -32% | -42% | 5288 | -35% | -59% | 23% of 5418 | +17665% |
| soltracker | 14704 | 14684 | -19% | -50% | 14603 | -33% | -59% | 14266 | -37% | -64% | 15% of 14691 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21030 | 21000 | -18% | -44% | 20893 | -32% | -58% | 20459 | -36% | -63% | 18% of 21011 | +4631% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6684 | 6677 | -15% | -41% | 6635 | -40% | -60% | 6504 | -43% | -65% | 23% of 6681 | +13827% |
| pass | 14346 | 14323 | -20% | -44% | 14258 | -28% | -56% | 13955 | -33% | -62% | 16% of 14330 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16374 | 16352 | -20% | -51% | 16264 | -34% | -60% | 15907 | -38% | -65% | 17% of 16360 | +98% |
| yes | 4656 | 4648 | -11% | -2% | 4629 | -25% | -12% | 4552 | -27% | -22% | 25% of 4651 | +20561% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15579 | 15556 | -18% | -48% | 15475 | -32% | -58% | 15145 | -36% | -63% | 17% of 15567 | +99% |
| yes | 5425 | 5418 | -18% | -12% | 5392 | -32% | -42% | 5288 | -35% | -59% | 23% of 5418 | +17665% |
