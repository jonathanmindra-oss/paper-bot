# Coin tracker

Updated 2026-12-31 16:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21028 (each once, at first sight)
- Scam filter: 14344 pass, 6684 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5423 | 5414 | -18% | -12% | 5391 | -32% | -42% | 5285 | -35% | -59% | 23% of 5414 | +17668% |
| soltracker | 14704 | 14684 | -19% | -50% | 14603 | -33% | -59% | 14252 | -37% | -64% | 15% of 14691 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21028 | 20996 | -18% | -44% | 20892 | -32% | -58% | 20442 | -36% | -63% | 18% of 21007 | +4632% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6684 | 6675 | -15% | -41% | 6634 | -40% | -60% | 6497 | -43% | -65% | 23% of 6679 | +13829% |
| pass | 14344 | 14321 | -20% | -44% | 14258 | -28% | -56% | 13945 | -33% | -62% | 16% of 14328 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16374 | 16351 | -20% | -51% | 16264 | -34% | -60% | 15893 | -38% | -65% | 17% of 16359 | +98% |
| yes | 4654 | 4645 | -11% | -2% | 4628 | -25% | -12% | 4549 | -27% | -22% | 25% of 4648 | +20565% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15579 | 15556 | -18% | -48% | 15475 | -32% | -58% | 15131 | -36% | -63% | 17% of 15567 | +99% |
| yes | 5423 | 5414 | -18% | -12% | 5391 | -32% | -42% | 5285 | -35% | -59% | 23% of 5414 | +17668% |
