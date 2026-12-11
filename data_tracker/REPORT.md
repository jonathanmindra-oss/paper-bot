# Coin tracker

Updated 2026-12-11 21:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9147 (each once, at first sight)
- Scam filter: 6743 pass, 2404 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3059 | 3051 | -14% | -2% | 3023 | -22% | -7% | 2904 | -25% | -13% | 16% of 3051 | +30190% |
| soltracker | 5052 | 5029 | -17% | -49% | 4925 | -29% | -60% | 4617 | -33% | -64% | 15% of 5032 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9147 | 9112 | -15% | -25% | 8982 | -26% | -51% | 8564 | -31% | -57% | 18% of 9119 | +10225% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2404 | 2400 | -7% | -6% | 2366 | -33% | -48% | 2263 | -35% | -57% | 22% of 2401 | +38585% |
| pass | 6743 | 6712 | -17% | -32% | 6616 | -24% | -51% | 6301 | -29% | -57% | 16% of 6718 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6133 | 6108 | -18% | -49% | 5997 | -30% | -60% | 5654 | -35% | -65% | 17% of 6112 | +101% |
| yes | 3014 | 3004 | -8% | -1% | 2985 | -18% | -4% | 2910 | -23% | -9% | 20% of 3007 | +30570% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6062 | 6035 | -15% | -42% | 5933 | -28% | -57% | 5634 | -33% | -62% | 19% of 6042 | +100% |
| yes | 3059 | 3051 | -14% | -2% | 3023 | -22% | -7% | 2904 | -25% | -13% | 16% of 3051 | +30190% |
