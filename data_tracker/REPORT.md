# Coin tracker

Updated 2026-12-14 00:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10394 (each once, at first sight)
- Scam filter: 7573 pass, 2821 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3313 | 3310 | -14% | -2% | 3292 | -24% | -9% | 3222 | -28% | -17% | 17% of 3310 | +27729% |
| soltracker | 6058 | 6022 | -17% | -51% | 5908 | -32% | -60% | 5574 | -35% | -64% | 16% of 6025 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10394 | 10351 | -16% | -31% | 10220 | -29% | -54% | 9820 | -33% | -59% | 18% of 10358 | +8998% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2821 | 2808 | -9% | -12% | 2761 | -36% | -56% | 2617 | -37% | -61% | 23% of 2809 | +33085% |
| pass | 7573 | 7543 | -18% | -35% | 7459 | -26% | -53% | 7203 | -31% | -58% | 17% of 7549 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7191 | 7153 | -19% | -50% | 7039 | -33% | -61% | 6699 | -37% | -65% | 17% of 7157 | +101% |
| yes | 3203 | 3198 | -8% | -1% | 3181 | -19% | -4% | 3121 | -24% | -10% | 21% of 3201 | +28691% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7055 | 7015 | -16% | -46% | 6902 | -31% | -58% | 6572 | -35% | -62% | 19% of 7022 | +100% |
| yes | 3313 | 3310 | -14% | -2% | 3292 | -24% | -9% | 3222 | -28% | -17% | 17% of 3310 | +27729% |
