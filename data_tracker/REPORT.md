# Coin tracker

Updated 2026-12-14 16:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10711 (each once, at first sight)
- Scam filter: 7762 pass, 2949 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3372 | 3364 | -14% | -2% | 3340 | -24% | -9% | 3287 | -28% | -18% | 17% of 3364 | +27332% |
| soltracker | 6318 | 6305 | -18% | -51% | 6224 | -31% | -60% | 5852 | -36% | -65% | 16% of 6308 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10711 | 10686 | -16% | -32% | 10581 | -28% | -54% | 10159 | -33% | -59% | 18% of 10693 | +8695% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2949 | 2941 | -10% | -15% | 2905 | -37% | -56% | 2736 | -38% | -62% | 23% of 2942 | +31449% |
| pass | 7762 | 7745 | -18% | -36% | 7676 | -25% | -53% | 7423 | -31% | -59% | 16% of 7751 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7465 | 7448 | -19% | -50% | 7363 | -32% | -61% | 6983 | -37% | -65% | 17% of 7452 | +101% |
| yes | 3246 | 3238 | -8% | -1% | 3218 | -19% | -4% | 3176 | -24% | -10% | 21% of 3241 | +28363% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7313 | 7296 | -17% | -46% | 7215 | -30% | -58% | 6846 | -36% | -63% | 19% of 7303 | +100% |
| yes | 3372 | 3364 | -14% | -2% | 3340 | -24% | -9% | 3287 | -28% | -18% | 17% of 3364 | +27332% |
