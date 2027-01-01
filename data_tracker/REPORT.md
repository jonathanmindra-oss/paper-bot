# Coin tracker

Updated 2027-01-01 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21495 (each once, at first sight)
- Scam filter: 14690 pass, 6805 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5537 | 5530 | -19% | -13% | 5515 | -32% | -44% | 5420 | -36% | -61% | 24% of 5530 | +17273% |
| soltracker | 15060 | 15022 | -19% | -50% | 14948 | -33% | -59% | 14695 | -37% | -64% | 15% of 15029 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21495 | 21446 | -18% | -44% | 21358 | -32% | -57% | 21012 | -36% | -63% | 19% of 21457 | +4532% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6805 | 6792 | -15% | -40% | 6773 | -40% | -60% | 6681 | -43% | -65% | 23% of 6796 | +13546% |
| pass | 14690 | 14654 | -20% | -44% | 14585 | -29% | -56% | 14331 | -33% | -62% | 17% of 14661 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16764 | 16722 | -20% | -51% | 16641 | -34% | -60% | 16363 | -39% | -65% | 17% of 16730 | +98% |
| yes | 4731 | 4724 | -12% | -2% | 4717 | -25% | -13% | 4649 | -28% | -24% | 25% of 4727 | +20179% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15932 | 15890 | -18% | -48% | 15817 | -32% | -58% | 15566 | -36% | -63% | 17% of 15901 | +98% |
| yes | 5537 | 5530 | -19% | -13% | 5515 | -32% | -44% | 5420 | -36% | -61% | 24% of 5530 | +17273% |
