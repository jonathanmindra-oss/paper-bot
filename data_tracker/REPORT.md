# Coin tracker

Updated 2026-12-09 11:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7670 (each once, at first sight)
- Scam filter: 5617 pass, 2053 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2703 | 2699 | -12% | -1% | 2684 | -20% | -5% | 2566 | -22% | -9% | 14% of 2699 | +33993% |
| soltracker | 3907 | 3893 | -17% | -49% | 3825 | -29% | -59% | 3468 | -40% | -64% | 15% of 3896 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7670 | 7649 | -14% | -18% | 7566 | -25% | -46% | 7098 | -32% | -54% | 18% of 7656 | +12119% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2053 | 2048 | -6% | -3% | 2024 | -32% | -34% | 1905 | -33% | -50% | 22% of 2049 | +45083% |
| pass | 5617 | 5601 | -17% | -25% | 5542 | -23% | -48% | 5193 | -32% | -54% | 16% of 5607 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4886 | 4870 | -18% | -47% | 4797 | -30% | -59% | 4414 | -40% | -64% | 17% of 4874 | +100% |
| yes | 2784 | 2779 | -8% | -0% | 2769 | -17% | -3% | 2684 | -21% | -7% | 19% of 2782 | +32949% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4953 | 4936 | -15% | -40% | 4868 | -28% | -56% | 4518 | -38% | -61% | 20% of 4943 | +98% |
| yes | 2703 | 2699 | -12% | -1% | 2684 | -20% | -5% | 2566 | -22% | -9% | 14% of 2699 | +33993% |
