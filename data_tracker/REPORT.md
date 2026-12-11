# Coin tracker

Updated 2026-12-11 12:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8921 (each once, at first sight)
- Scam filter: 6572 pass, 2349 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3007 | 3006 | -14% | -2% | 2980 | -22% | -7% | 2833 | -24% | -12% | 16% of 3006 | +30624% |
| soltracker | 4876 | 4857 | -17% | -49% | 4785 | -29% | -60% | 4383 | -33% | -64% | 15% of 4860 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8921 | 8897 | -15% | -25% | 8800 | -26% | -51% | 8265 | -30% | -56% | 18% of 8904 | +10433% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2349 | 2345 | -7% | -6% | 2316 | -34% | -47% | 2196 | -34% | -57% | 22% of 2346 | +39414% |
| pass | 6572 | 6552 | -17% | -31% | 6484 | -23% | -51% | 6069 | -28% | -56% | 16% of 6558 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5942 | 5922 | -18% | -48% | 5846 | -30% | -60% | 5402 | -34% | -64% | 17% of 5926 | +100% |
| yes | 2979 | 2975 | -8% | -1% | 2954 | -18% | -4% | 2863 | -22% | -9% | 20% of 2978 | +30889% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5888 | 5865 | -15% | -42% | 5794 | -28% | -57% | 5406 | -33% | -62% | 19% of 5872 | +99% |
| yes | 3007 | 3006 | -14% | -2% | 2980 | -22% | -7% | 2833 | -24% | -12% | 16% of 3006 | +30624% |
