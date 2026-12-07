# Coin tracker

Updated 2026-12-07 18:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6756 (each once, at first sight)
- Scam filter: 4917 pass, 1839 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1103 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2467 | 2460 | -11% | -1% | 2420 | -16% | -4% | 2305 | -19% | -7% | 13% of 2460 | +37694% |
| soltracker | 3215 | 3184 | -15% | -48% | 3102 | -28% | -60% | 2848 | -40% | -64% | 15% of 3187 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6756 | 6715 | -13% | -13% | 6594 | -24% | -41% | 6099 | -31% | -52% | 18% of 6722 | +13893% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1839 | 1826 | -5% | -2% | 1802 | -31% | -26% | 1696 | -32% | -40% | 20% of 1827 | +50621% |
| pass | 4917 | 4889 | -15% | -20% | 4792 | -21% | -44% | 4403 | -31% | -53% | 17% of 4895 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4127 | 4094 | -16% | -46% | 4004 | -29% | -58% | 3638 | -39% | -64% | 17% of 4098 | +104% |
| yes | 2629 | 2621 | -7% | -0% | 2590 | -15% | -3% | 2461 | -19% | -6% | 18% of 2624 | +35220% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4275 | 4241 | -13% | -38% | 4160 | -28% | -56% | 3780 | -39% | -62% | 20% of 4248 | +100% |
| yes | 2467 | 2460 | -11% | -1% | 2420 | -16% | -4% | 2305 | -19% | -7% | 13% of 2460 | +37694% |
