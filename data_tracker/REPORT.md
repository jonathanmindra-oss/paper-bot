# Coin tracker

Updated 2026-12-10 17:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8414 (each once, at first sight)
- Scam filter: 6185 pass, 2229 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2870 | 2857 | -13% | -1% | 2829 | -20% | -6% | 2733 | -24% | -11% | 15% of 2857 | +32256% |
| soltracker | 4495 | 4468 | -17% | -49% | 4363 | -29% | -59% | 4033 | -32% | -64% | 15% of 4471 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8414 | 8372 | -15% | -22% | 8241 | -26% | -49% | 7821 | -29% | -55% | 18% of 8379 | +11135% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2229 | 2219 | -6% | -4% | 2188 | -33% | -40% | 2090 | -33% | -54% | 22% of 2220 | +41713% |
| pass | 6185 | 6153 | -18% | -29% | 6053 | -23% | -50% | 5731 | -28% | -55% | 16% of 6159 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5524 | 5494 | -18% | -48% | 5381 | -30% | -59% | 5019 | -33% | -64% | 17% of 5498 | +100% |
| yes | 2890 | 2878 | -8% | -1% | 2860 | -17% | -3% | 2802 | -22% | -8% | 19% of 2881 | +31903% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5518 | 5489 | -15% | -41% | 5386 | -28% | -56% | 5062 | -32% | -61% | 19% of 5496 | +98% |
| yes | 2870 | 2857 | -13% | -1% | 2829 | -20% | -6% | 2733 | -24% | -11% | 15% of 2857 | +32256% |
