# Coin tracker

Updated 2026-12-13 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10166 (each once, at first sight)
- Scam filter: 7428 pass, 2738 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3288 | 3280 | -15% | -2% | 3264 | -24% | -9% | 3169 | -27% | -16% | 17% of 3280 | +27967% |
| soltracker | 5854 | 5823 | -17% | -51% | 5740 | -31% | -60% | 5380 | -36% | -65% | 15% of 5826 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10166 | 10125 | -15% | -30% | 10027 | -28% | -53% | 9575 | -32% | -59% | 18% of 10132 | +9169% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2738 | 2724 | -8% | -10% | 2693 | -36% | -55% | 2533 | -37% | -60% | 23% of 2725 | +33917% |
| pass | 7428 | 7401 | -18% | -35% | 7334 | -25% | -53% | 7042 | -31% | -58% | 17% of 7407 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6986 | 6954 | -19% | -50% | 6869 | -32% | -61% | 6487 | -37% | -65% | 17% of 6958 | +101% |
| yes | 3180 | 3171 | -8% | -1% | 3158 | -19% | -4% | 3088 | -23% | -10% | 21% of 3174 | +28900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6852 | 6819 | -16% | -45% | 6737 | -30% | -58% | 6380 | -35% | -62% | 19% of 6826 | +100% |
| yes | 3288 | 3280 | -15% | -2% | 3264 | -24% | -9% | 3169 | -27% | -16% | 17% of 3280 | +27967% |
