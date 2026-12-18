# Coin tracker

Updated 2026-12-18 08:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13016 (each once, at first sight)
- Scam filter: 9260 pass, 3756 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3827 | 3825 | -16% | -3% | 3804 | -27% | -14% | 3700 | -31% | -24% | 19% of 3825 | +24007% |
| soltracker | 8188 | 8159 | -19% | -51% | 8063 | -30% | -61% | 7673 | -36% | -65% | 16% of 8166 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13016 | 12982 | -17% | -38% | 12866 | -29% | -56% | 12377 | -34% | -61% | 18% of 12993 | +7169% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3756 | 3746 | -12% | -28% | 3700 | -39% | -60% | 3557 | -41% | -65% | 23% of 3750 | +24710% |
| pass | 9260 | 9236 | -19% | -40% | 9166 | -25% | -55% | 8820 | -31% | -60% | 16% of 9243 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9443 | 9413 | -20% | -51% | 9312 | -32% | -61% | 8900 | -37% | -65% | 17% of 9421 | +103% |
| yes | 3573 | 3569 | -10% | -1% | 3554 | -22% | -6% | 3477 | -26% | -12% | 22% of 3572 | +25688% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9163 | 9131 | -18% | -48% | 9036 | -29% | -59% | 8651 | -35% | -63% | 18% of 9142 | +103% |
| yes | 3827 | 3825 | -16% | -3% | 3804 | -27% | -14% | 3700 | -31% | -24% | 19% of 3825 | +24007% |
