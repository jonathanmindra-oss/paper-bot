# Coin tracker

Updated 2026-12-10 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8134 (each once, at first sight)
- Scam filter: 5967 pass, 2167 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2808 | 2803 | -13% | -1% | 2775 | -20% | -5% | 2685 | -24% | -10% | 14% of 2803 | +32882% |
| soltracker | 4272 | 4255 | -17% | -49% | 4144 | -29% | -59% | 3825 | -40% | -64% | 15% of 4258 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8134 | 8108 | -14% | -20% | 7972 | -25% | -48% | 7567 | -33% | -55% | 18% of 8115 | +11507% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2167 | 2162 | -6% | -4% | 2127 | -32% | -39% | 2024 | -33% | -52% | 22% of 2163 | +42906% |
| pass | 5967 | 5946 | -17% | -27% | 5845 | -23% | -49% | 5543 | -33% | -55% | 16% of 5952 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5284 | 5265 | -18% | -48% | 5144 | -30% | -59% | 4798 | -40% | -64% | 17% of 5269 | +100% |
| yes | 2850 | 2843 | -8% | -1% | 2828 | -17% | -3% | 2769 | -22% | -8% | 19% of 2846 | +32263% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5300 | 5279 | -15% | -41% | 5171 | -28% | -56% | 4868 | -39% | -61% | 19% of 5286 | +98% |
| yes | 2808 | 2803 | -13% | -1% | 2775 | -20% | -5% | 2685 | -24% | -10% | 14% of 2803 | +32882% |
