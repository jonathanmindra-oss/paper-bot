# Coin tracker

Updated 2026-12-11 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8911 (each once, at first sight)
- Scam filter: 6563 pass, 2348 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3006 | 3005 | -14% | -2% | 2979 | -22% | -7% | 2830 | -24% | -12% | 16% of 3005 | +30635% |
| soltracker | 4867 | 4850 | -17% | -49% | 4785 | -29% | -60% | 4383 | -33% | -64% | 15% of 4853 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8911 | 8889 | -15% | -25% | 8799 | -26% | -51% | 8262 | -30% | -56% | 18% of 8896 | +10434% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2348 | 2341 | -7% | -6% | 2315 | -34% | -47% | 2195 | -34% | -57% | 22% of 2342 | +39431% |
| pass | 6563 | 6548 | -17% | -31% | 6484 | -23% | -51% | 6067 | -28% | -56% | 16% of 6554 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5933 | 5915 | -18% | -48% | 5846 | -30% | -60% | 5402 | -34% | -64% | 17% of 5919 | +100% |
| yes | 2978 | 2974 | -8% | -1% | 2953 | -18% | -4% | 2860 | -22% | -9% | 20% of 2977 | +30900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5879 | 5858 | -15% | -42% | 5794 | -28% | -57% | 5406 | -33% | -62% | 19% of 5865 | +99% |
| yes | 3006 | 3005 | -14% | -2% | 2979 | -22% | -7% | 2830 | -24% | -12% | 16% of 3005 | +30635% |
