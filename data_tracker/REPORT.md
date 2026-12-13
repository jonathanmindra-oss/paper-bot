# Coin tracker

Updated 2026-12-13 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10305 (each once, at first sight)
- Scam filter: 7519 pass, 2786 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3298 | 3297 | -15% | -2% | 3283 | -24% | -9% | 3199 | -28% | -17% | 17% of 3297 | +27805% |
| soltracker | 5984 | 5955 | -17% | -51% | 5837 | -32% | -60% | 5514 | -35% | -65% | 16% of 5958 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10305 | 10271 | -15% | -31% | 10140 | -29% | -53% | 9738 | -32% | -59% | 18% of 10278 | +9068% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2786 | 2775 | -9% | -11% | 2732 | -36% | -56% | 2594 | -37% | -61% | 23% of 2776 | +33435% |
| pass | 7519 | 7496 | -18% | -35% | 7408 | -26% | -53% | 7144 | -31% | -58% | 17% of 7502 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7116 | 7086 | -19% | -50% | 6968 | -33% | -61% | 6634 | -37% | -65% | 17% of 7090 | +101% |
| yes | 3189 | 3185 | -8% | -1% | 3172 | -19% | -4% | 3104 | -24% | -10% | 21% of 3188 | +28773% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6981 | 6948 | -16% | -45% | 6831 | -31% | -58% | 6513 | -35% | -62% | 19% of 6955 | +100% |
| yes | 3298 | 3297 | -15% | -2% | 3283 | -24% | -9% | 3199 | -28% | -17% | 17% of 3297 | +27805% |
