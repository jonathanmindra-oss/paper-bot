# Coin tracker

Updated 2027-01-01 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21421 (each once, at first sight)
- Scam filter: 14633 pass, 6788 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5521 | 5520 | -19% | -13% | 5509 | -32% | -44% | 5403 | -36% | -61% | 24% of 5520 | +17292% |
| soltracker | 15001 | 14975 | -19% | -50% | 14903 | -33% | -59% | 14646 | -37% | -64% | 15% of 14982 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21421 | 21390 | -18% | -43% | 21307 | -32% | -57% | 20947 | -36% | -63% | 19% of 21401 | +4543% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6788 | 6779 | -15% | -40% | 6763 | -40% | -60% | 6658 | -43% | -65% | 23% of 6783 | +13566% |
| pass | 14633 | 14611 | -20% | -44% | 14544 | -29% | -56% | 14289 | -33% | -62% | 17% of 14618 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16698 | 16670 | -20% | -51% | 16595 | -34% | -60% | 16310 | -38% | -65% | 17% of 16678 | +98% |
| yes | 4723 | 4720 | -12% | -2% | 4712 | -25% | -13% | 4637 | -28% | -24% | 25% of 4723 | +20200% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15874 | 15844 | -18% | -48% | 15772 | -32% | -58% | 15518 | -36% | -63% | 17% of 15855 | +98% |
| yes | 5521 | 5520 | -19% | -13% | 5509 | -32% | -44% | 5403 | -36% | -61% | 24% of 5520 | +17292% |
