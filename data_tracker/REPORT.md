# Coin tracker

Updated 2026-12-07 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6710 (each once, at first sight)
- Scam filter: 4883 pass, 1827 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1231 | -31% | -27% | 1092 | -41% | -51% | 36% of 1242 | +63% |
| jup_trend | 2458 | 2447 | -11% | -1% | 2415 | -16% | -4% | 2293 | -19% | -7% | 13% of 2447 | +37771% |
| soltracker | 3177 | 3153 | -15% | -48% | 3100 | -28% | -60% | 2822 | -40% | -64% | 15% of 3156 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6710 | 6671 | -12% | -12% | 6580 | -24% | -41% | 6051 | -31% | -52% | 18% of 6678 | +13922% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1827 | 1822 | -5% | -2% | 1798 | -31% | -26% | 1684 | -32% | -41% | 20% of 1823 | +50734% |
| pass | 4883 | 4849 | -15% | -19% | 4782 | -21% | -44% | 4367 | -30% | -53% | 17% of 4855 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4087 | 4060 | -16% | -46% | 3994 | -29% | -59% | 3602 | -39% | -64% | 17% of 4064 | +104% |
| yes | 2623 | 2611 | -7% | -0% | 2586 | -15% | -3% | 2449 | -19% | -6% | 18% of 2614 | +35274% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4238 | 4210 | -13% | -38% | 4151 | -28% | -56% | 3744 | -39% | -62% | 21% of 4217 | +100% |
| yes | 2458 | 2447 | -11% | -1% | 2415 | -16% | -4% | 2293 | -19% | -7% | 13% of 2447 | +37771% |
