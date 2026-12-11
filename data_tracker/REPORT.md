# Coin tracker

Updated 2026-12-11 13:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8934 (each once, at first sight)
- Scam filter: 6583 pass, 2351 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3009 | 3006 | -14% | -2% | 2982 | -22% | -7% | 2833 | -24% | -12% | 16% of 3006 | +30604% |
| soltracker | 4887 | 4864 | -17% | -49% | 4793 | -29% | -60% | 4399 | -33% | -64% | 15% of 4867 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8934 | 8904 | -15% | -25% | 8810 | -26% | -51% | 8281 | -30% | -56% | 18% of 8911 | +10422% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2351 | 2347 | -7% | -6% | 2318 | -34% | -47% | 2201 | -34% | -57% | 22% of 2348 | +39380% |
| pass | 6583 | 6557 | -18% | -31% | 6492 | -24% | -51% | 6080 | -28% | -56% | 16% of 6563 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5953 | 5929 | -18% | -48% | 5855 | -30% | -60% | 5418 | -34% | -64% | 17% of 5933 | +100% |
| yes | 2981 | 2975 | -8% | -1% | 2955 | -18% | -4% | 2863 | -22% | -9% | 20% of 2978 | +30879% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5899 | 5872 | -15% | -42% | 5802 | -28% | -57% | 5422 | -33% | -62% | 19% of 5879 | +99% |
| yes | 3009 | 3006 | -14% | -2% | 2982 | -22% | -7% | 2833 | -24% | -12% | 16% of 3006 | +30604% |
