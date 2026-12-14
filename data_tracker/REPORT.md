# Coin tracker

Updated 2026-12-14 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10469 (each once, at first sight)
- Scam filter: 7618 pass, 2851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3324 | 3320 | -14% | -2% | 3308 | -24% | -9% | 3245 | -28% | -18% | 17% of 3320 | +27596% |
| soltracker | 6122 | 6117 | -18% | -51% | 6023 | -32% | -60% | 5667 | -36% | -65% | 16% of 6120 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10469 | 10456 | -16% | -31% | 10350 | -29% | -54% | 9935 | -33% | -59% | 18% of 10463 | +8886% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2851 | 2850 | -9% | -13% | 2808 | -37% | -56% | 2659 | -38% | -62% | 23% of 2851 | +32533% |
| pass | 7618 | 7606 | -18% | -36% | 7542 | -26% | -53% | 7276 | -31% | -59% | 16% of 7612 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7256 | 7249 | -19% | -51% | 7154 | -33% | -61% | 6795 | -37% | -65% | 17% of 7253 | +101% |
| yes | 3213 | 3207 | -8% | -1% | 3196 | -19% | -4% | 3140 | -24% | -10% | 21% of 3210 | +28557% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7119 | 7110 | -16% | -46% | 7016 | -31% | -58% | 6664 | -35% | -63% | 19% of 7117 | +100% |
| yes | 3324 | 3320 | -14% | -2% | 3308 | -24% | -9% | 3245 | -28% | -18% | 17% of 3320 | +27596% |
