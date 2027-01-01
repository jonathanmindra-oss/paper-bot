# Coin tracker

Updated 2027-01-01 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21478 (each once, at first sight)
- Scam filter: 14675 pass, 6803 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5536 | 5530 | -19% | -13% | 5515 | -32% | -44% | 5416 | -36% | -61% | 24% of 5530 | +17273% |
| soltracker | 15044 | 15009 | -19% | -50% | 14936 | -33% | -59% | 14687 | -37% | -64% | 15% of 15016 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21478 | 21433 | -18% | -44% | 21346 | -32% | -57% | 21001 | -36% | -63% | 19% of 21444 | +4535% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6803 | 6788 | -15% | -40% | 6770 | -40% | -60% | 6677 | -43% | -65% | 23% of 6792 | +13552% |
| pass | 14675 | 14645 | -20% | -44% | 14576 | -29% | -56% | 14324 | -33% | -62% | 17% of 14652 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16748 | 16709 | -20% | -51% | 16629 | -34% | -60% | 16355 | -39% | -65% | 17% of 16717 | +98% |
| yes | 4730 | 4724 | -12% | -2% | 4717 | -25% | -13% | 4646 | -28% | -24% | 25% of 4727 | +20179% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15916 | 15877 | -18% | -48% | 15805 | -32% | -58% | 15559 | -36% | -63% | 17% of 15888 | +98% |
| yes | 5536 | 5530 | -19% | -13% | 5515 | -32% | -44% | 5416 | -36% | -61% | 24% of 5530 | +17273% |
