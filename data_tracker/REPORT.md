# Coin tracker

Updated 2026-12-07 21:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6819 (each once, at first sight)
- Scam filter: 4971 pass, 1848 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1117 | -41% | -52% | 36% of 1242 | +63% |
| jup_trend | 2488 | 2480 | -10% | -1% | 2443 | -17% | -4% | 2331 | -19% | -7% | 13% of 2480 | +37340% |
| soltracker | 3257 | 3237 | -15% | -48% | 3141 | -28% | -60% | 2896 | -40% | -64% | 15% of 3240 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6819 | 6787 | -12% | -13% | 6655 | -24% | -41% | 6181 | -31% | -52% | 18% of 6794 | +13766% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1848 | 1843 | -5% | -2% | 1816 | -31% | -27% | 1724 | -33% | -41% | 20% of 1844 | +50232% |
| pass | 4971 | 4944 | -15% | -20% | 4839 | -21% | -44% | 4457 | -31% | -54% | 17% of 4950 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4179 | 4152 | -16% | -46% | 4047 | -29% | -58% | 3698 | -39% | -64% | 17% of 4156 | +103% |
| yes | 2640 | 2635 | -7% | -0% | 2608 | -15% | -3% | 2483 | -19% | -7% | 18% of 2638 | +34978% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4317 | 4293 | -13% | -38% | 4198 | -28% | -56% | 3836 | -39% | -62% | 20% of 4300 | +100% |
| yes | 2488 | 2480 | -10% | -1% | 2443 | -17% | -4% | 2331 | -19% | -7% | 13% of 2480 | +37340% |
