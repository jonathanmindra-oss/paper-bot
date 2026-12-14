# Coin tracker

Updated 2026-12-14 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10552 (each once, at first sight)
- Scam filter: 7655 pass, 2897 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3334 | 3331 | -14% | -2% | 3314 | -24% | -9% | 3255 | -28% | -18% | 17% of 3331 | +27546% |
| soltracker | 6196 | 6172 | -18% | -51% | 6104 | -32% | -61% | 5715 | -36% | -65% | 16% of 6175 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10552 | 10521 | -16% | -31% | 10437 | -29% | -54% | 9993 | -33% | -59% | 18% of 10528 | +8813% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2897 | 2885 | -9% | -12% | 2843 | -37% | -56% | 2682 | -38% | -62% | 23% of 2886 | +32134% |
| pass | 7655 | 7636 | -18% | -35% | 7594 | -26% | -53% | 7311 | -31% | -59% | 16% of 7642 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7334 | 7308 | -19% | -50% | 7236 | -33% | -61% | 6844 | -37% | -65% | 17% of 7312 | +100% |
| yes | 3218 | 3213 | -8% | -1% | 3201 | -19% | -4% | 3149 | -24% | -10% | 21% of 3216 | +28513% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7192 | 7164 | -16% | -46% | 7097 | -31% | -58% | 6712 | -36% | -63% | 19% of 7171 | +100% |
| yes | 3334 | 3331 | -14% | -2% | 3314 | -24% | -9% | 3255 | -28% | -18% | 17% of 3331 | +27546% |
