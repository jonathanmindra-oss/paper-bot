# Coin tracker

Updated 2026-12-07 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6661 (each once, at first sight)
- Scam filter: 4844 pass, 1817 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1211 | -32% | -28% | 1077 | -40% | -50% | 35% of 1242 | +64% |
| jup_trend | 2443 | 2435 | -11% | -1% | 2407 | -16% | -4% | 2286 | -18% | -7% | 12% of 2435 | +37897% |
| soltracker | 3143 | 3114 | -15% | -49% | 3098 | -28% | -60% | 2801 | -40% | -64% | 15% of 3117 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6661 | 6621 | -12% | -12% | 6551 | -24% | -41% | 6012 | -31% | -52% | 18% of 6628 | +13983% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1817 | 1806 | -5% | -2% | 1788 | -31% | -26% | 1672 | -32% | -40% | 20% of 1807 | +51017% |
| pass | 4844 | 4815 | -15% | -19% | 4763 | -21% | -44% | 4340 | -30% | -53% | 17% of 4821 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4050 | 4021 | -16% | -46% | 3975 | -29% | -59% | 3572 | -39% | -64% | 17% of 4025 | +104% |
| yes | 2611 | 2600 | -7% | -0% | 2576 | -15% | -3% | 2440 | -19% | -6% | 18% of 2603 | +35411% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4204 | 4172 | -13% | -38% | 4130 | -28% | -56% | 3712 | -39% | -61% | 21% of 4179 | +101% |
| yes | 2443 | 2435 | -11% | -1% | 2407 | -16% | -4% | 2286 | -18% | -7% | 12% of 2435 | +37897% |
