# Coin tracker

Updated 2027-01-01 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21193 (each once, at first sight)
- Scam filter: 14467 pass, 6726 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5475 | 5470 | -19% | -13% | 5432 | -32% | -43% | 5339 | -35% | -60% | 24% of 5470 | +17536% |
| soltracker | 14818 | 14790 | -19% | -50% | 14715 | -33% | -59% | 14411 | -37% | -64% | 15% of 14797 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21193 | 21157 | -19% | -44% | 21044 | -32% | -58% | 20651 | -36% | -63% | 19% of 21168 | +4599% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6726 | 6716 | -15% | -41% | 6690 | -40% | -60% | 6561 | -43% | -65% | 23% of 6720 | +13714% |
| pass | 14467 | 14441 | -20% | -44% | 14354 | -28% | -56% | 14090 | -33% | -62% | 17% of 14448 | +350% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16501 | 16471 | -20% | -51% | 16387 | -34% | -60% | 16063 | -38% | -65% | 17% of 16479 | +98% |
| yes | 4692 | 4686 | -12% | -2% | 4657 | -24% | -12% | 4588 | -28% | -23% | 25% of 4689 | +20438% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15692 | 15661 | -18% | -48% | 15586 | -32% | -58% | 15286 | -36% | -63% | 17% of 15672 | +99% |
| yes | 5475 | 5470 | -19% | -13% | 5432 | -32% | -43% | 5339 | -35% | -60% | 24% of 5470 | +17536% |
