# Coin tracker

Updated 2027-01-01 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21680 (each once, at first sight)
- Scam filter: 14827 pass, 6853 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5586 | 5580 | -19% | -13% | 5536 | -32% | -45% | 5455 | -36% | -62% | 24% of 5580 | +17208% |
| soltracker | 15198 | 15166 | -19% | -50% | 15039 | -33% | -59% | 14775 | -37% | -64% | 15% of 15173 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21680 | 21638 | -18% | -43% | 21469 | -32% | -57% | 21127 | -36% | -63% | 18% of 21649 | +4509% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6853 | 6840 | -15% | -40% | 6799 | -40% | -60% | 6707 | -43% | -65% | 23% of 6844 | +13495% |
| pass | 14827 | 14798 | -20% | -44% | 14670 | -28% | -56% | 14420 | -33% | -62% | 17% of 14805 | +344% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16911 | 16876 | -20% | -51% | 16742 | -34% | -60% | 16452 | -39% | -64% | 17% of 16884 | +98% |
| yes | 4769 | 4762 | -12% | -2% | 4727 | -25% | -13% | 4675 | -28% | -24% | 25% of 4765 | +20136% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16068 | 16032 | -18% | -48% | 15907 | -32% | -58% | 15646 | -36% | -63% | 17% of 16043 | +98% |
| yes | 5586 | 5580 | -19% | -13% | 5536 | -32% | -45% | 5455 | -36% | -62% | 24% of 5580 | +17208% |
