# Coin tracker

Updated 2026-12-13 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10195 (each once, at first sight)
- Scam filter: 7449 pass, 2746 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3289 | 3284 | -15% | -2% | 3267 | -24% | -9% | 3172 | -28% | -17% | 17% of 3284 | +27941% |
| soltracker | 5882 | 5851 | -17% | -51% | 5753 | -31% | -60% | 5392 | -35% | -65% | 16% of 5854 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10195 | 10155 | -15% | -30% | 10043 | -28% | -53% | 9590 | -32% | -59% | 18% of 10162 | +9155% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2746 | 2734 | -8% | -10% | 2698 | -36% | -55% | 2537 | -37% | -60% | 23% of 2735 | +33854% |
| pass | 7449 | 7421 | -18% | -35% | 7345 | -25% | -53% | 7053 | -31% | -58% | 17% of 7427 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7014 | 6982 | -19% | -50% | 6882 | -32% | -61% | 6502 | -36% | -65% | 17% of 6986 | +100% |
| yes | 3181 | 3173 | -8% | -1% | 3161 | -19% | -4% | 3088 | -23% | -10% | 21% of 3176 | +28873% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6880 | 6845 | -16% | -45% | 6750 | -30% | -58% | 6392 | -35% | -62% | 19% of 6852 | +100% |
| yes | 3289 | 3284 | -15% | -2% | 3267 | -24% | -9% | 3172 | -28% | -17% | 17% of 3284 | +27941% |
