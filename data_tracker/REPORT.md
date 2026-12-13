# Coin tracker

Updated 2026-12-13 18:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10210 (each once, at first sight)
- Scam filter: 7456 pass, 2754 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3290 | 3288 | -15% | -2% | 3267 | -24% | -9% | 3174 | -28% | -17% | 17% of 3288 | +27941% |
| soltracker | 5896 | 5866 | -17% | -51% | 5753 | -31% | -60% | 5401 | -35% | -65% | 16% of 5869 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10210 | 10174 | -15% | -30% | 10043 | -28% | -53% | 9601 | -32% | -59% | 18% of 10181 | +9155% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2754 | 2741 | -8% | -10% | 2698 | -36% | -55% | 2540 | -37% | -60% | 23% of 2742 | +33854% |
| pass | 7456 | 7433 | -18% | -35% | 7345 | -25% | -53% | 7061 | -31% | -58% | 17% of 7439 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7028 | 6997 | -19% | -50% | 6882 | -32% | -61% | 6511 | -36% | -65% | 17% of 7001 | +100% |
| yes | 3182 | 3177 | -8% | -1% | 3161 | -19% | -4% | 3090 | -24% | -10% | 21% of 3180 | +28873% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6894 | 6860 | -16% | -45% | 6750 | -30% | -58% | 6401 | -35% | -62% | 19% of 6867 | +100% |
| yes | 3290 | 3288 | -15% | -2% | 3267 | -24% | -9% | 3174 | -28% | -17% | 17% of 3288 | +27941% |
