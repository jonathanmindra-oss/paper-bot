# Coin tracker

Updated 2026-12-13 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10101 (each once, at first sight)
- Scam filter: 7386 pass, 2715 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3273 | 3270 | -14% | -2% | 3250 | -24% | -9% | 3153 | -27% | -16% | 17% of 3270 | +28087% |
| soltracker | 5802 | 5782 | -17% | -50% | 5707 | -31% | -60% | 5332 | -36% | -64% | 15% of 5785 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10101 | 10075 | -15% | -30% | 9980 | -28% | -53% | 9511 | -32% | -59% | 18% of 10082 | +9212% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2715 | 2706 | -8% | -9% | 2678 | -36% | -55% | 2503 | -36% | -60% | 23% of 2707 | +34106% |
| pass | 7386 | 7369 | -18% | -35% | 7302 | -25% | -53% | 7008 | -31% | -58% | 17% of 7375 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6932 | 6911 | -19% | -50% | 6836 | -32% | -61% | 6436 | -37% | -65% | 17% of 6915 | +101% |
| yes | 3169 | 3164 | -8% | -1% | 3144 | -19% | -4% | 3075 | -23% | -10% | 21% of 3167 | +29028% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6802 | 6779 | -16% | -45% | 6704 | -30% | -58% | 6332 | -35% | -62% | 19% of 6786 | +100% |
| yes | 3273 | 3270 | -14% | -2% | 3250 | -24% | -9% | 3153 | -27% | -16% | 17% of 3270 | +28087% |
