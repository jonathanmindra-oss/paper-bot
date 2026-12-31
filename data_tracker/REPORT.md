# Coin tracker

Updated 2026-12-31 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21134 (each once, at first sight)
- Scam filter: 14424 pass, 6710 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5454 | 5448 | -19% | -12% | 5414 | -32% | -43% | 5323 | -35% | -59% | 24% of 5448 | +17594% |
| soltracker | 14779 | 14751 | -19% | -50% | 14686 | -33% | -59% | 14369 | -37% | -64% | 15% of 14758 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21134 | 21096 | -18% | -44% | 20998 | -32% | -58% | 20596 | -36% | -63% | 18% of 21107 | +4609% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6710 | 6702 | -15% | -41% | 6675 | -40% | -60% | 6548 | -43% | -65% | 23% of 6706 | +13745% |
| pass | 14424 | 14394 | -20% | -44% | 14323 | -28% | -56% | 14048 | -33% | -62% | 16% of 14401 | +350% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16457 | 16427 | -20% | -51% | 16353 | -34% | -60% | 16018 | -38% | -65% | 17% of 16435 | +99% |
| yes | 4677 | 4669 | -11% | -2% | 4645 | -24% | -12% | 4578 | -27% | -22% | 25% of 4672 | +20490% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15654 | 15622 | -18% | -48% | 15558 | -32% | -58% | 15247 | -36% | -63% | 17% of 15633 | +99% |
| yes | 5454 | 5448 | -19% | -12% | 5414 | -32% | -43% | 5323 | -35% | -59% | 24% of 5448 | +17594% |
