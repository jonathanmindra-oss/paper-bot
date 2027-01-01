# Coin tracker

Updated 2027-01-01 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21570 (each once, at first sight)
- Scam filter: 14748 pass, 6822 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5554 | 5545 | -19% | -13% | 5520 | -32% | -44% | 5434 | -36% | -61% | 24% of 5545 | +17258% |
| soltracker | 15118 | 15081 | -19% | -50% | 14977 | -33% | -59% | 14723 | -37% | -64% | 15% of 15088 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21570 | 21520 | -18% | -44% | 21392 | -32% | -57% | 21054 | -36% | -63% | 18% of 21531 | +4525% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6822 | 6809 | -15% | -40% | 6779 | -40% | -60% | 6693 | -43% | -65% | 23% of 6813 | +13534% |
| pass | 14748 | 14711 | -20% | -44% | 14613 | -28% | -56% | 14361 | -33% | -62% | 17% of 14718 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16826 | 16785 | -20% | -51% | 16672 | -34% | -60% | 16395 | -39% | -65% | 17% of 16793 | +98% |
| yes | 4744 | 4735 | -12% | -2% | 4720 | -25% | -13% | 4659 | -28% | -24% | 25% of 4738 | +20166% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15990 | 15949 | -18% | -48% | 15846 | -32% | -58% | 15594 | -36% | -63% | 17% of 15960 | +98% |
| yes | 5554 | 5545 | -19% | -13% | 5520 | -32% | -44% | 5434 | -36% | -61% | 24% of 5545 | +17258% |
