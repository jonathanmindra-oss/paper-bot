# Coin tracker

Updated 2026-12-15 17:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11355 (each once, at first sight)
- Scam filter: 8170 pass, 3185 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3494 | 3490 | -14% | -2% | 3470 | -25% | -10% | 3380 | -29% | -19% | 18% of 3490 | +26311% |
| soltracker | 6842 | 6812 | -19% | -51% | 6719 | -32% | -61% | 6343 | -36% | -65% | 16% of 6816 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11355 | 11317 | -16% | -34% | 11204 | -29% | -54% | 10740 | -33% | -60% | 18% of 11325 | +8216% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3185 | 3172 | -11% | -18% | 3125 | -38% | -58% | 2964 | -39% | -63% | 23% of 3173 | +29242% |
| pass | 8170 | 8145 | -19% | -37% | 8079 | -26% | -54% | 7776 | -31% | -59% | 16% of 8152 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8021 | 7988 | -20% | -51% | 7887 | -33% | -61% | 7492 | -37% | -65% | 17% of 7993 | +100% |
| yes | 3334 | 3329 | -8% | -1% | 3317 | -20% | -5% | 3248 | -24% | -11% | 21% of 3332 | +27518% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7835 | 7801 | -17% | -46% | 7708 | -31% | -58% | 7334 | -36% | -63% | 18% of 7809 | +99% |
| yes | 3494 | 3490 | -14% | -2% | 3470 | -25% | -10% | 3380 | -29% | -19% | 18% of 3490 | +26311% |
