# Coin tracker

Updated 2026-12-07 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6837 (each once, at first sight)
- Scam filter: 4985 pass, 1852 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1117 | -41% | -52% | 36% of 1242 | +63% |
| jup_trend | 2495 | 2482 | -11% | -1% | 2444 | -17% | -4% | 2334 | -19% | -7% | 13% of 2482 | +37324% |
| soltracker | 3269 | 3247 | -15% | -48% | 3154 | -28% | -60% | 2905 | -40% | -64% | 15% of 3250 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6837 | 6799 | -12% | -13% | 6669 | -24% | -41% | 6193 | -31% | -52% | 18% of 6806 | +13737% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1852 | 1847 | -5% | -2% | 1822 | -31% | -27% | 1727 | -33% | -41% | 20% of 1848 | +50067% |
| pass | 4985 | 4952 | -15% | -20% | 4847 | -21% | -44% | 4466 | -31% | -54% | 17% of 4958 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4194 | 4163 | -16% | -46% | 4060 | -29% | -58% | 3708 | -40% | -64% | 17% of 4167 | +103% |
| yes | 2643 | 2636 | -7% | -0% | 2609 | -15% | -3% | 2485 | -19% | -7% | 18% of 2639 | +34965% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4328 | 4303 | -13% | -38% | 4211 | -28% | -56% | 3845 | -39% | -62% | 20% of 4310 | +100% |
| yes | 2495 | 2482 | -11% | -1% | 2444 | -17% | -4% | 2334 | -19% | -7% | 13% of 2482 | +37324% |
