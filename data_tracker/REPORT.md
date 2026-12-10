# Coin tracker

Updated 2026-12-10 22:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8589 (each once, at first sight)
- Scam filter: 6320 pass, 2269 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2911 | 2898 | -13% | -1% | 2854 | -20% | -6% | 2763 | -25% | -11% | 15% of 2898 | +31974% |
| soltracker | 4632 | 4597 | -17% | -49% | 4458 | -29% | -59% | 4106 | -32% | -64% | 15% of 4600 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8589 | 8540 | -15% | -23% | 8359 | -26% | -49% | 7922 | -29% | -55% | 18% of 8547 | +10978% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2269 | 2259 | -7% | -5% | 2215 | -33% | -41% | 2116 | -33% | -54% | 22% of 2260 | +41206% |
| pass | 6320 | 6281 | -17% | -30% | 6144 | -23% | -50% | 5806 | -28% | -56% | 16% of 6287 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5672 | 5633 | -18% | -48% | 5482 | -30% | -60% | 5098 | -33% | -64% | 17% of 5637 | +100% |
| yes | 2917 | 2907 | -8% | -1% | 2877 | -18% | -4% | 2824 | -22% | -8% | 19% of 2910 | +31714% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5652 | 5616 | -15% | -42% | 5479 | -29% | -56% | 5133 | -32% | -61% | 19% of 5623 | +97% |
| yes | 2911 | 2898 | -13% | -1% | 2854 | -20% | -6% | 2763 | -25% | -11% | 15% of 2898 | +31974% |
