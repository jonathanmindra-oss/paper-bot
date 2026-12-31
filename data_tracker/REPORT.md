# Coin tracker

Updated 2026-12-31 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21141 (each once, at first sight)
- Scam filter: 14428 pass, 6713 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5457 | 5451 | -19% | -12% | 5418 | -32% | -43% | 5325 | -35% | -59% | 24% of 5451 | +17581% |
| soltracker | 14783 | 14758 | -19% | -50% | 14686 | -33% | -59% | 14369 | -37% | -64% | 15% of 14765 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21141 | 21106 | -18% | -44% | 21002 | -32% | -58% | 20598 | -36% | -63% | 19% of 21117 | +4608% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6713 | 6702 | -15% | -41% | 6677 | -40% | -60% | 6548 | -43% | -65% | 23% of 6706 | +13740% |
| pass | 14428 | 14404 | -20% | -44% | 14325 | -28% | -56% | 14050 | -33% | -62% | 17% of 14411 | +350% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16460 | 16434 | -20% | -51% | 16354 | -34% | -60% | 16019 | -38% | -65% | 17% of 16442 | +99% |
| yes | 4681 | 4672 | -11% | -2% | 4648 | -24% | -12% | 4579 | -27% | -22% | 25% of 4675 | +20477% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15658 | 15629 | -18% | -48% | 15558 | -32% | -58% | 15247 | -36% | -63% | 17% of 15640 | +99% |
| yes | 5457 | 5451 | -19% | -12% | 5418 | -32% | -43% | 5325 | -35% | -59% | 24% of 5451 | +17581% |
