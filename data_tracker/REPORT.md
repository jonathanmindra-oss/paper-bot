# Coin tracker

Updated 2026-12-11 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9089 (each once, at first sight)
- Scam filter: 6694 pass, 2395 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3045 | 3036 | -14% | -2% | 3010 | -22% | -7% | 2886 | -25% | -12% | 16% of 3036 | +30320% |
| soltracker | 5006 | 4996 | -16% | -49% | 4892 | -29% | -60% | 4559 | -33% | -64% | 15% of 4999 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9089 | 9066 | -15% | -25% | 8936 | -26% | -51% | 8490 | -30% | -57% | 18% of 9073 | +10277% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2395 | 2389 | -7% | -6% | 2351 | -33% | -48% | 2249 | -35% | -57% | 22% of 2390 | +38830% |
| pass | 6694 | 6677 | -17% | -32% | 6585 | -24% | -51% | 6241 | -29% | -57% | 16% of 6683 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6086 | 6072 | -18% | -49% | 5957 | -30% | -60% | 5592 | -34% | -65% | 17% of 6076 | +101% |
| yes | 3003 | 2994 | -8% | -1% | 2979 | -18% | -4% | 2898 | -23% | -9% | 20% of 2997 | +30631% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6018 | 6004 | -15% | -42% | 5900 | -28% | -57% | 5578 | -33% | -62% | 19% of 6011 | +99% |
| yes | 3045 | 3036 | -14% | -2% | 3010 | -22% | -7% | 2886 | -25% | -12% | 16% of 3036 | +30320% |
