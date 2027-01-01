# Coin tracker

Updated 2027-01-01 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21197 (each once, at first sight)
- Scam filter: 14470 pass, 6727 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5479 | 5470 | -19% | -13% | 5434 | -32% | -43% | 5342 | -35% | -60% | 24% of 5470 | +17529% |
| soltracker | 14818 | 14790 | -19% | -50% | 14722 | -33% | -59% | 14417 | -37% | -64% | 15% of 14797 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21197 | 21157 | -19% | -44% | 21053 | -32% | -58% | 20660 | -36% | -63% | 19% of 21168 | +4597% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6727 | 6716 | -15% | -41% | 6692 | -40% | -60% | 6562 | -43% | -65% | 23% of 6720 | +13710% |
| pass | 14470 | 14441 | -20% | -44% | 14361 | -28% | -56% | 14098 | -33% | -62% | 17% of 14448 | +349% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16501 | 16471 | -20% | -51% | 16394 | -34% | -60% | 16069 | -38% | -65% | 17% of 16479 | +98% |
| yes | 4696 | 4686 | -12% | -2% | 4659 | -24% | -12% | 4591 | -28% | -23% | 25% of 4689 | +20429% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15692 | 15661 | -18% | -48% | 15593 | -32% | -58% | 15292 | -36% | -63% | 17% of 15672 | +99% |
| yes | 5479 | 5470 | -19% | -13% | 5434 | -32% | -43% | 5342 | -35% | -60% | 24% of 5470 | +17529% |
