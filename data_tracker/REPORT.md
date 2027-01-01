# Coin tracker

Updated 2027-01-01 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21649 (each once, at first sight)
- Scam filter: 14805 pass, 6844 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5580 | 5566 | -19% | -13% | 5530 | -32% | -45% | 5450 | -36% | -62% | 24% of 5566 | +17227% |
| soltracker | 15173 | 15133 | -19% | -50% | 15011 | -33% | -59% | 14754 | -37% | -64% | 15% of 15140 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21649 | 21593 | -18% | -44% | 21435 | -32% | -57% | 21101 | -36% | -63% | 18% of 21604 | +4516% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6844 | 6826 | -15% | -40% | 6788 | -40% | -60% | 6703 | -43% | -65% | 23% of 6830 | +13517% |
| pass | 14805 | 14767 | -20% | -44% | 14647 | -28% | -56% | 14398 | -33% | -62% | 17% of 14774 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16884 | 16841 | -20% | -51% | 16711 | -34% | -60% | 16430 | -39% | -64% | 17% of 16849 | +98% |
| yes | 4765 | 4752 | -12% | -2% | 4724 | -25% | -13% | 4671 | -28% | -24% | 25% of 4755 | +20149% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16043 | 16001 | -18% | -48% | 15879 | -32% | -58% | 15625 | -36% | -63% | 17% of 16012 | +98% |
| yes | 5580 | 5566 | -19% | -13% | 5530 | -32% | -45% | 5450 | -36% | -62% | 24% of 5566 | +17227% |
