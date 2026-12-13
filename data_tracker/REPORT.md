# Coin tracker

Updated 2026-12-13 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10210 (each once, at first sight)
- Scam filter: 7456 pass, 2754 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3290 | 3289 | -15% | -2% | 3269 | -24% | -9% | 3175 | -28% | -17% | 17% of 3289 | +27924% |
| soltracker | 5896 | 5866 | -17% | -51% | 5763 | -31% | -60% | 5412 | -35% | -65% | 16% of 5869 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10210 | 10175 | -15% | -30% | 10055 | -28% | -53% | 9613 | -32% | -59% | 18% of 10182 | +9144% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2754 | 2741 | -8% | -10% | 2702 | -36% | -55% | 2543 | -37% | -60% | 23% of 2742 | +33804% |
| pass | 7456 | 7434 | -18% | -35% | 7353 | -25% | -53% | 7070 | -31% | -58% | 17% of 7440 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7028 | 6997 | -19% | -50% | 6892 | -33% | -61% | 6523 | -36% | -65% | 17% of 7001 | +100% |
| yes | 3182 | 3178 | -8% | -1% | 3163 | -19% | -4% | 3090 | -24% | -10% | 21% of 3181 | +28854% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6894 | 6860 | -16% | -45% | 6760 | -30% | -58% | 6412 | -35% | -62% | 19% of 6867 | +100% |
| yes | 3290 | 3289 | -15% | -2% | 3269 | -24% | -9% | 3175 | -28% | -17% | 17% of 3289 | +27924% |
