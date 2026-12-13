# Coin tracker

Updated 2026-12-13 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10002 (each once, at first sight)
- Scam filter: 7319 pass, 2683 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3258 | 3249 | -15% | -2% | 3235 | -24% | -9% | 3130 | -27% | -16% | 17% of 3249 | +28217% |
| soltracker | 5717 | 5698 | -18% | -50% | 5631 | -31% | -60% | 5251 | -35% | -65% | 15% of 5701 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10002 | 9970 | -16% | -30% | 9889 | -28% | -53% | 9409 | -32% | -58% | 18% of 9977 | +9296% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2683 | 2673 | -8% | -9% | 2647 | -36% | -54% | 2470 | -36% | -60% | 23% of 2674 | +34504% |
| pass | 7319 | 7297 | -18% | -35% | 7242 | -25% | -53% | 6939 | -31% | -58% | 17% of 7303 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6847 | 6827 | -19% | -50% | 6757 | -32% | -61% | 6349 | -36% | -65% | 17% of 6831 | +101% |
| yes | 3155 | 3143 | -8% | -1% | 3132 | -19% | -4% | 3060 | -23% | -10% | 21% of 3146 | +29139% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6718 | 6695 | -16% | -45% | 6628 | -30% | -58% | 6253 | -35% | -62% | 19% of 6702 | +100% |
| yes | 3258 | 3249 | -15% | -2% | 3235 | -24% | -9% | 3130 | -27% | -16% | 17% of 3249 | +28217% |
