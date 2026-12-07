# Coin tracker

Updated 2026-12-07 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6659 (each once, at first sight)
- Scam filter: 4842 pass, 1817 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1203 | -32% | -28% | 1071 | -40% | -50% | 35% of 1242 | +64% |
| jup_trend | 2441 | 2435 | -11% | -1% | 2406 | -16% | -4% | 2284 | -18% | -7% | 12% of 2435 | +37912% |
| soltracker | 3143 | 3114 | -15% | -49% | 3098 | -28% | -60% | 2801 | -40% | -64% | 15% of 3117 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6659 | 6621 | -12% | -12% | 6542 | -24% | -41% | 6004 | -31% | -52% | 18% of 6628 | +14003% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1817 | 1806 | -5% | -2% | 1788 | -31% | -26% | 1670 | -32% | -40% | 20% of 1807 | +51017% |
| pass | 4842 | 4815 | -15% | -19% | 4754 | -21% | -44% | 4334 | -30% | -53% | 17% of 4821 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4050 | 4021 | -16% | -46% | 3971 | -29% | -59% | 3568 | -39% | -64% | 17% of 4025 | +104% |
| yes | 2609 | 2600 | -7% | -0% | 2571 | -15% | -3% | 2436 | -19% | -6% | 18% of 2603 | +35480% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4204 | 4172 | -13% | -38% | 4122 | -28% | -56% | 3706 | -39% | -61% | 21% of 4179 | +101% |
| yes | 2441 | 2435 | -11% | -1% | 2406 | -16% | -4% | 2284 | -18% | -7% | 12% of 2435 | +37912% |
