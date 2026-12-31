# Coin tracker

Updated 2026-12-31 15:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21007 (each once, at first sight)
- Scam filter: 14328 pass, 6679 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5414 | 5410 | -18% | -12% | 5386 | -32% | -42% | 5277 | -35% | -59% | 23% of 5410 | +17685% |
| soltracker | 14691 | 14660 | -19% | -50% | 14581 | -33% | -59% | 14236 | -37% | -64% | 15% of 14667 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21007 | 20968 | -18% | -44% | 20865 | -32% | -58% | 20418 | -36% | -63% | 18% of 20979 | +4637% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6679 | 6667 | -15% | -41% | 6623 | -40% | -60% | 6488 | -43% | -65% | 23% of 6671 | +13852% |
| pass | 14328 | 14301 | -20% | -44% | 14242 | -28% | -56% | 13930 | -33% | -62% | 16% of 14308 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16359 | 16326 | -20% | -51% | 16242 | -34% | -60% | 15874 | -38% | -65% | 17% of 16334 | +98% |
| yes | 4648 | 4642 | -11% | -2% | 4623 | -25% | -12% | 4544 | -27% | -22% | 25% of 4645 | +20587% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15567 | 15532 | -18% | -48% | 15453 | -32% | -58% | 15115 | -36% | -63% | 17% of 15543 | +99% |
| yes | 5414 | 5410 | -18% | -12% | 5386 | -32% | -42% | 5277 | -35% | -59% | 23% of 5410 | +17685% |
