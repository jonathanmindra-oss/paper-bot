# Coin tracker

Updated 2026-12-13 17:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10182 (each once, at first sight)
- Scam filter: 7440 pass, 2742 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3289 | 3283 | -15% | -2% | 3266 | -24% | -9% | 3171 | -28% | -17% | 17% of 3283 | +27950% |
| soltracker | 5869 | 5836 | -17% | -51% | 5746 | -31% | -60% | 5392 | -35% | -65% | 15% of 5839 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10182 | 10139 | -15% | -30% | 10035 | -28% | -53% | 9589 | -32% | -59% | 18% of 10146 | +9162% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2742 | 2732 | -8% | -10% | 2698 | -36% | -55% | 2537 | -37% | -60% | 23% of 2733 | +33854% |
| pass | 7440 | 7407 | -18% | -35% | 7337 | -25% | -53% | 7052 | -31% | -58% | 17% of 7413 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7001 | 6967 | -19% | -50% | 6875 | -32% | -61% | 6501 | -36% | -65% | 17% of 6971 | +100% |
| yes | 3181 | 3172 | -8% | -1% | 3160 | -19% | -4% | 3088 | -23% | -10% | 21% of 3175 | +28882% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6867 | 6830 | -16% | -45% | 6743 | -30% | -58% | 6392 | -35% | -62% | 19% of 6837 | +100% |
| yes | 3289 | 3283 | -15% | -2% | 3266 | -24% | -9% | 3171 | -28% | -17% | 17% of 3283 | +27950% |
