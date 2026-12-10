# Coin tracker

Updated 2026-12-10 17:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8412 (each once, at first sight)
- Scam filter: 6183 pass, 2229 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2868 | 2855 | -13% | -1% | 2828 | -20% | -6% | 2731 | -24% | -11% | 15% of 2855 | +32267% |
| soltracker | 4495 | 4468 | -17% | -49% | 4363 | -29% | -59% | 4033 | -32% | -64% | 15% of 4471 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8412 | 8370 | -15% | -22% | 8240 | -26% | -49% | 7819 | -29% | -55% | 18% of 8377 | +11136% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2229 | 2219 | -6% | -4% | 2188 | -33% | -40% | 2089 | -33% | -54% | 22% of 2220 | +41713% |
| pass | 6183 | 6151 | -18% | -29% | 6052 | -23% | -50% | 5730 | -28% | -55% | 16% of 6157 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5524 | 5493 | -18% | -48% | 5381 | -30% | -59% | 5019 | -33% | -64% | 17% of 5497 | +100% |
| yes | 2888 | 2877 | -8% | -1% | 2859 | -17% | -3% | 2800 | -22% | -8% | 19% of 2880 | +31914% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5518 | 5489 | -15% | -41% | 5386 | -28% | -56% | 5062 | -32% | -61% | 19% of 5496 | +98% |
| yes | 2868 | 2855 | -13% | -1% | 2828 | -20% | -6% | 2731 | -24% | -11% | 15% of 2855 | +32267% |
