# Coin tracker

Updated 2027-01-01 16:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21514 (each once, at first sight)
- Scam filter: 14705 pass, 6809 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5540 | 5535 | -19% | -13% | 5517 | -32% | -44% | 5424 | -36% | -61% | 24% of 5535 | +17267% |
| soltracker | 15076 | 15037 | -19% | -50% | 14953 | -33% | -59% | 14700 | -37% | -64% | 15% of 15044 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21514 | 21466 | -18% | -44% | 21365 | -32% | -57% | 21021 | -36% | -63% | 19% of 21477 | +4531% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6809 | 6799 | -15% | -40% | 6773 | -40% | -60% | 6681 | -43% | -65% | 23% of 6803 | +13546% |
| pass | 14705 | 14667 | -20% | -44% | 14592 | -29% | -56% | 14340 | -33% | -62% | 17% of 14674 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16780 | 16739 | -20% | -51% | 16647 | -34% | -60% | 16369 | -39% | -65% | 17% of 16747 | +98% |
| yes | 4734 | 4727 | -12% | -2% | 4718 | -25% | -13% | 4652 | -28% | -24% | 25% of 4730 | +20174% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15948 | 15905 | -18% | -48% | 15822 | -32% | -58% | 15571 | -36% | -63% | 17% of 15916 | +98% |
| yes | 5540 | 5535 | -19% | -13% | 5517 | -32% | -44% | 5424 | -36% | -61% | 24% of 5535 | +17267% |
