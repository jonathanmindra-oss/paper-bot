# Coin tracker

Updated 2026-12-11 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9149 (each once, at first sight)
- Scam filter: 6744 pass, 2405 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3061 | 3053 | -14% | -2% | 3024 | -22% | -7% | 2905 | -26% | -13% | 16% of 3053 | +30180% |
| soltracker | 5052 | 5029 | -17% | -49% | 4925 | -29% | -60% | 4617 | -33% | -64% | 15% of 5032 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9149 | 9114 | -15% | -25% | 8983 | -26% | -51% | 8565 | -31% | -57% | 18% of 9121 | +10223% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2405 | 2400 | -7% | -6% | 2366 | -33% | -48% | 2263 | -35% | -57% | 23% of 2401 | +38585% |
| pass | 6744 | 6714 | -17% | -32% | 6617 | -24% | -51% | 6302 | -29% | -57% | 16% of 6720 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6133 | 6109 | -18% | -49% | 5997 | -30% | -60% | 5654 | -35% | -65% | 17% of 6113 | +101% |
| yes | 3016 | 3005 | -8% | -1% | 2986 | -18% | -4% | 2911 | -23% | -9% | 20% of 3008 | +30560% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6062 | 6035 | -15% | -42% | 5933 | -28% | -57% | 5634 | -33% | -62% | 19% of 6042 | +100% |
| yes | 3061 | 3053 | -14% | -2% | 3024 | -22% | -7% | 2905 | -26% | -13% | 16% of 3053 | +30180% |
