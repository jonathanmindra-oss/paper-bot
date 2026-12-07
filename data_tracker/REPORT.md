# Coin tracker

Updated 2026-12-07 18:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6742 (each once, at first sight)
- Scam filter: 4910 pass, 1832 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1099 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2466 | 2455 | -11% | -1% | 2420 | -16% | -4% | 2302 | -19% | -7% | 13% of 2455 | +37694% |
| soltracker | 3202 | 3174 | -15% | -48% | 3102 | -28% | -60% | 2839 | -40% | -64% | 15% of 3177 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6742 | 6700 | -12% | -13% | 6594 | -24% | -41% | 6083 | -31% | -52% | 18% of 6707 | +13893% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1832 | 1825 | -5% | -2% | 1802 | -31% | -26% | 1690 | -32% | -40% | 20% of 1826 | +50621% |
| pass | 4910 | 4875 | -15% | -20% | 4792 | -21% | -44% | 4393 | -31% | -53% | 17% of 4881 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4114 | 4083 | -16% | -46% | 4004 | -29% | -58% | 3626 | -39% | -64% | 17% of 4087 | +104% |
| yes | 2628 | 2617 | -7% | -0% | 2590 | -15% | -3% | 2457 | -19% | -6% | 18% of 2620 | +35220% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4262 | 4231 | -13% | -38% | 4160 | -28% | -56% | 3767 | -39% | -62% | 21% of 4238 | +100% |
| yes | 2466 | 2455 | -11% | -1% | 2420 | -16% | -4% | 2302 | -19% | -7% | 13% of 2455 | +37694% |
