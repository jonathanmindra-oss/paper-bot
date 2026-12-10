# Coin tracker

Updated 2026-12-10 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7995 (each once, at first sight)
- Scam filter: 5862 pass, 2133 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2778 | 2772 | -13% | -1% | 2739 | -20% | -5% | 2654 | -23% | -10% | 14% of 2772 | +33311% |
| soltracker | 4160 | 4133 | -16% | -49% | 4056 | -29% | -60% | 3720 | -40% | -64% | 15% of 4136 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7995 | 7958 | -14% | -20% | 7850 | -26% | -48% | 7433 | -33% | -54% | 18% of 7965 | +11684% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2133 | 2124 | -6% | -4% | 2098 | -32% | -38% | 1982 | -33% | -51% | 22% of 2125 | +43498% |
| pass | 5862 | 5834 | -17% | -27% | 5752 | -23% | -49% | 5451 | -33% | -55% | 16% of 5840 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5162 | 5131 | -17% | -47% | 5044 | -30% | -59% | 4684 | -40% | -64% | 17% of 5135 | +100% |
| yes | 2833 | 2827 | -8% | -0% | 2806 | -17% | -3% | 2749 | -21% | -8% | 19% of 2830 | +32515% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5191 | 5160 | -15% | -40% | 5085 | -28% | -56% | 4765 | -39% | -61% | 20% of 5167 | +98% |
| yes | 2778 | 2772 | -13% | -1% | 2739 | -20% | -5% | 2654 | -23% | -10% | 14% of 2772 | +33311% |
