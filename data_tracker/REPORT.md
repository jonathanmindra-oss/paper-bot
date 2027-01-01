# Coin tracker

Updated 2027-01-01 14:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21429 (each once, at first sight)
- Scam filter: 14639 pass, 6790 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5526 | 5521 | -19% | -13% | 5511 | -32% | -44% | 5408 | -36% | -61% | 24% of 5521 | +17286% |
| soltracker | 15005 | 14982 | -19% | -50% | 14912 | -33% | -59% | 14652 | -37% | -64% | 15% of 14989 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21429 | 21398 | -18% | -43% | 21318 | -32% | -57% | 20958 | -36% | -63% | 19% of 21409 | +4541% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6790 | 6781 | -15% | -40% | 6764 | -40% | -60% | 6663 | -43% | -65% | 23% of 6785 | +13564% |
| pass | 14639 | 14617 | -20% | -44% | 14554 | -29% | -56% | 14295 | -33% | -62% | 17% of 14624 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16704 | 16678 | -20% | -51% | 16606 | -34% | -60% | 16317 | -38% | -65% | 17% of 16686 | +98% |
| yes | 4725 | 4720 | -12% | -2% | 4712 | -25% | -13% | 4641 | -28% | -24% | 25% of 4723 | +20200% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15877 | 15851 | -18% | -48% | 15781 | -32% | -58% | 15524 | -36% | -63% | 17% of 15862 | +98% |
| yes | 5526 | 5521 | -19% | -13% | 5511 | -32% | -44% | 5408 | -36% | -61% | 24% of 5521 | +17286% |
