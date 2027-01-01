# Coin tracker

Updated 2027-01-01 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21530 (each once, at first sight)
- Scam filter: 14717 pass, 6813 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5544 | 5538 | -19% | -13% | 5518 | -32% | -44% | 5428 | -36% | -61% | 24% of 5538 | +17264% |
| soltracker | 15088 | 15053 | -19% | -50% | 14959 | -33% | -59% | 14704 | -37% | -64% | 15% of 15060 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21530 | 21485 | -18% | -44% | 21372 | -32% | -57% | 21029 | -36% | -63% | 18% of 21496 | +4529% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6813 | 6801 | -15% | -40% | 6777 | -40% | -60% | 6683 | -43% | -65% | 23% of 6805 | +13538% |
| pass | 14717 | 14684 | -20% | -44% | 14595 | -29% | -56% | 14346 | -33% | -62% | 17% of 14691 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16793 | 16757 | -20% | -51% | 16653 | -34% | -60% | 16374 | -39% | -65% | 17% of 16765 | +98% |
| yes | 4737 | 4728 | -12% | -2% | 4719 | -25% | -13% | 4655 | -28% | -24% | 25% of 4731 | +20170% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15960 | 15921 | -18% | -48% | 15828 | -32% | -58% | 15575 | -36% | -63% | 17% of 15932 | +98% |
| yes | 5544 | 5538 | -19% | -13% | 5518 | -32% | -44% | 5428 | -36% | -61% | 24% of 5538 | +17264% |
