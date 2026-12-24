# Coin tracker

Updated 2026-12-24 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16922 (each once, at first sight)
- Scam filter: 11733 pass, 5189 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4568 | 4561 | -17% | -6% | 4531 | -29% | -26% | 4436 | -33% | -41% | 21% of 4561 | +20171% |
| soltracker | 11397 | 11361 | -18% | -51% | 11259 | -31% | -60% | 10843 | -33% | -64% | 16% of 11368 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16922 | 16875 | -17% | -42% | 16744 | -30% | -57% | 16238 | -33% | -62% | 18% of 16886 | +5534% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5189 | 5173 | -13% | -38% | 5117 | -38% | -60% | 4909 | -40% | -65% | 23% of 5177 | +17901% |
| pass | 11733 | 11702 | -19% | -43% | 11627 | -26% | -56% | 11329 | -30% | -61% | 16% of 11709 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12853 | 12815 | -19% | -51% | 12705 | -32% | -61% | 12265 | -35% | -65% | 17% of 12823 | +105% |
| yes | 4069 | 4060 | -10% | -2% | 4039 | -23% | -8% | 3973 | -26% | -17% | 23% of 4063 | +22615% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12328 | 12288 | -17% | -49% | 12187 | -30% | -59% | 11776 | -33% | -63% | 17% of 12299 | +105% |
| yes | 4568 | 4561 | -17% | -6% | 4531 | -29% | -26% | 4436 | -33% | -41% | 21% of 4561 | +20171% |
