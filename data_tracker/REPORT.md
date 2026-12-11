# Coin tracker

Updated 2026-12-11 14:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8944 (each once, at first sight)
- Scam filter: 6592 pass, 2352 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3012 | 3009 | -14% | -2% | 2986 | -22% | -7% | 2836 | -25% | -12% | 16% of 3009 | +30563% |
| soltracker | 4894 | 4884 | -16% | -49% | 4809 | -29% | -60% | 4421 | -33% | -64% | 15% of 4887 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8944 | 8927 | -15% | -25% | 8829 | -26% | -51% | 8305 | -30% | -56% | 18% of 8934 | +10400% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2352 | 2350 | -7% | -6% | 2324 | -34% | -47% | 2205 | -34% | -57% | 22% of 2351 | +39279% |
| pass | 6592 | 6577 | -17% | -32% | 6505 | -24% | -51% | 6100 | -28% | -56% | 16% of 6583 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5961 | 5949 | -18% | -49% | 5871 | -30% | -60% | 5441 | -34% | -64% | 17% of 5953 | +101% |
| yes | 2983 | 2978 | -8% | -1% | 2958 | -18% | -4% | 2864 | -22% | -9% | 20% of 2981 | +30848% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5906 | 5892 | -15% | -42% | 5817 | -28% | -57% | 5443 | -33% | -62% | 19% of 5899 | +99% |
| yes | 3012 | 3009 | -14% | -2% | 2986 | -22% | -7% | 2836 | -25% | -12% | 16% of 3009 | +30563% |
