# Coin tracker

Updated 2026-12-10 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8456 (each once, at first sight)
- Scam filter: 6217 pass, 2239 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2876 | 2868 | -13% | -1% | 2830 | -20% | -6% | 2739 | -24% | -11% | 15% of 2868 | +32245% |
| soltracker | 4531 | 4492 | -17% | -49% | 4383 | -29% | -60% | 4056 | -32% | -64% | 15% of 4495 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8456 | 8405 | -15% | -22% | 8262 | -26% | -49% | 7850 | -29% | -55% | 18% of 8412 | +11106% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2239 | 2228 | -6% | -4% | 2195 | -33% | -41% | 2098 | -33% | -54% | 22% of 2229 | +41581% |
| pass | 6217 | 6177 | -18% | -29% | 6067 | -23% | -50% | 5752 | -28% | -56% | 16% of 6183 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5562 | 5520 | -18% | -48% | 5402 | -30% | -60% | 5044 | -33% | -64% | 17% of 5524 | +100% |
| yes | 2894 | 2885 | -8% | -1% | 2860 | -17% | -3% | 2806 | -22% | -8% | 19% of 2888 | +31903% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5554 | 5511 | -15% | -41% | 5406 | -28% | -56% | 5085 | -32% | -61% | 19% of 5518 | +98% |
| yes | 2876 | 2868 | -13% | -1% | 2830 | -20% | -6% | 2739 | -24% | -11% | 15% of 2868 | +32245% |
