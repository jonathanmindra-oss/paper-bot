# Coin tracker

Updated 2027-01-01 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21316 (each once, at first sight)
- Scam filter: 14549 pass, 6767 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5509 | 5504 | -19% | -13% | 5483 | -32% | -44% | 5376 | -36% | -61% | 24% of 5504 | +17373% |
| soltracker | 14908 | 14888 | -19% | -50% | 14823 | -33% | -59% | 14543 | -37% | -64% | 15% of 14895 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21316 | 21287 | -18% | -44% | 21202 | -32% | -58% | 20819 | -36% | -63% | 19% of 21298 | +4565% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6767 | 6760 | -15% | -40% | 6726 | -40% | -60% | 6608 | -43% | -65% | 23% of 6764 | +13641% |
| pass | 14549 | 14527 | -20% | -44% | 14476 | -29% | -56% | 14211 | -33% | -62% | 17% of 14534 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16601 | 16577 | -20% | -51% | 16506 | -35% | -60% | 16203 | -38% | -65% | 17% of 16585 | +98% |
| yes | 4715 | 4710 | -12% | -2% | 4696 | -25% | -13% | 4616 | -28% | -23% | 25% of 4713 | +20268% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15781 | 15757 | -18% | -48% | 15693 | -32% | -58% | 15417 | -36% | -63% | 17% of 15768 | +98% |
| yes | 5509 | 5504 | -19% | -13% | 5483 | -32% | -44% | 5376 | -36% | -61% | 24% of 5504 | +17373% |
