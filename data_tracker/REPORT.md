# Coin tracker

Updated 2026-12-06 07:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5825 (each once, at first sight)
- Scam filter: 4214 pass, 1611 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1019 | 1010 | -8% | -8% | 962 | -32% | -30% | 847 | -39% | -49% | 35% of 1014 | +64% |
| jup_trend | 2255 | 2250 | -10% | -1% | 2229 | -16% | -3% | 2111 | -20% | -7% | 11% of 2250 | +40916% |
| soltracker | 2698 | 2681 | -15% | -50% | 2615 | -25% | -59% | 2331 | -38% | -64% | 14% of 2684 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5825 | 5795 | -12% | -10% | 5664 | -22% | -37% | 5158 | -30% | -51% | 16% of 5802 | +16159% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1611 | 1603 | -5% | -2% | 1558 | -28% | -18% | 1432 | -30% | -32% | 18% of 1604 | +58523% |
| pass | 4214 | 4192 | -15% | -18% | 4106 | -19% | -42% | 3726 | -30% | -52% | 16% of 4198 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3421 | 3403 | -16% | -47% | 3302 | -28% | -59% | 2937 | -39% | -64% | 17% of 3407 | +107% |
| yes | 2404 | 2392 | -7% | -0% | 2362 | -14% | -3% | 2221 | -18% | -6% | 16% of 2395 | +38614% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3556 | 3531 | -14% | -40% | 3421 | -26% | -56% | 3033 | -37% | -61% | 20% of 3538 | +104% |
| yes | 2255 | 2250 | -10% | -1% | 2229 | -16% | -3% | 2111 | -20% | -7% | 11% of 2250 | +40916% |
