# Coin tracker

Updated 2027-01-01 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21620 (each once, at first sight)
- Scam filter: 14787 pass, 6833 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5568 | 5560 | -19% | -13% | 5526 | -32% | -45% | 5445 | -36% | -62% | 24% of 5560 | +17239% |
| soltracker | 15154 | 15120 | -19% | -50% | 15000 | -33% | -59% | 14745 | -37% | -64% | 15% of 15127 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21620 | 21574 | -18% | -44% | 21420 | -32% | -57% | 21087 | -36% | -63% | 18% of 21585 | +4520% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6833 | 6819 | -15% | -40% | 6786 | -40% | -60% | 6700 | -43% | -65% | 23% of 6823 | +13521% |
| pass | 14787 | 14755 | -20% | -44% | 14634 | -28% | -56% | 14387 | -33% | -62% | 16% of 14762 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16864 | 16828 | -20% | -51% | 16698 | -34% | -60% | 16421 | -39% | -64% | 17% of 16836 | +98% |
| yes | 4756 | 4746 | -11% | -2% | 4722 | -25% | -13% | 4666 | -28% | -24% | 25% of 4749 | +20157% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16026 | 15988 | -18% | -48% | 15868 | -32% | -58% | 15616 | -36% | -63% | 17% of 15999 | +98% |
| yes | 5568 | 5560 | -19% | -13% | 5526 | -32% | -45% | 5445 | -36% | -62% | 24% of 5560 | +17239% |
