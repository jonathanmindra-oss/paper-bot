# Coin tracker

Updated 2027-01-01 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21348 (each once, at first sight)
- Scam filter: 14575 pass, 6773 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5513 | 5511 | -19% | -13% | 5489 | -32% | -44% | 5384 | -36% | -61% | 24% of 5511 | +17354% |
| soltracker | 14936 | 14910 | -19% | -50% | 14853 | -33% | -59% | 14569 | -37% | -64% | 15% of 14917 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21348 | 21316 | -18% | -44% | 21237 | -32% | -58% | 20852 | -36% | -63% | 19% of 21327 | +4558% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6773 | 6764 | -15% | -40% | 6741 | -40% | -60% | 6620 | -43% | -65% | 23% of 6768 | +13610% |
| pass | 14575 | 14552 | -20% | -44% | 14496 | -29% | -56% | 14232 | -33% | -62% | 17% of 14559 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16631 | 16604 | -20% | -51% | 16538 | -34% | -60% | 16230 | -38% | -65% | 17% of 16612 | +98% |
| yes | 4717 | 4712 | -12% | -2% | 4699 | -25% | -13% | 4622 | -28% | -23% | 25% of 4715 | +20256% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15809 | 15779 | -18% | -48% | 15722 | -32% | -58% | 15442 | -36% | -63% | 17% of 15790 | +98% |
| yes | 5513 | 5511 | -19% | -13% | 5489 | -32% | -44% | 5384 | -36% | -61% | 24% of 5511 | +17354% |
