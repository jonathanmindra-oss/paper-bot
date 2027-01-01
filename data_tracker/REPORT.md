# Coin tracker

Updated 2027-01-01 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21665 (each once, at first sight)
- Scam filter: 14815 pass, 6850 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5583 | 5568 | -19% | -13% | 5532 | -32% | -45% | 5453 | -36% | -62% | 24% of 5568 | +17220% |
| soltracker | 15186 | 15147 | -19% | -50% | 15024 | -33% | -59% | 14761 | -37% | -64% | 15% of 15154 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21665 | 21609 | -18% | -44% | 21450 | -32% | -57% | 21111 | -36% | -63% | 18% of 21620 | +4513% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6850 | 6829 | -15% | -40% | 6792 | -40% | -60% | 6703 | -43% | -65% | 23% of 6833 | +13509% |
| pass | 14815 | 14780 | -20% | -44% | 14658 | -28% | -56% | 14408 | -33% | -62% | 17% of 14787 | +344% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16899 | 16856 | -20% | -51% | 16725 | -34% | -60% | 16437 | -39% | -64% | 17% of 16864 | +98% |
| yes | 4766 | 4753 | -12% | -2% | 4725 | -25% | -13% | 4674 | -28% | -24% | 25% of 4756 | +20145% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16056 | 16015 | -18% | -48% | 15892 | -32% | -58% | 15632 | -36% | -63% | 17% of 16026 | +98% |
| yes | 5583 | 5568 | -19% | -13% | 5532 | -32% | -45% | 5453 | -36% | -62% | 24% of 5568 | +17220% |
