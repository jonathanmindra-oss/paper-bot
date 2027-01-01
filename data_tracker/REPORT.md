# Coin tracker

Updated 2027-01-01 18:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21584 (each once, at first sight)
- Scam filter: 14761 pass, 6823 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5559 | 5551 | -19% | -13% | 5521 | -32% | -45% | 5437 | -36% | -61% | 24% of 5551 | +17254% |
| soltracker | 15127 | 15097 | -19% | -50% | 14984 | -33% | -59% | 14729 | -37% | -64% | 15% of 15104 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21584 | 21542 | -18% | -44% | 21400 | -32% | -57% | 21063 | -36% | -63% | 18% of 21553 | +4524% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6823 | 6812 | -15% | -40% | 6781 | -40% | -60% | 6694 | -43% | -65% | 23% of 6816 | +13530% |
| pass | 14761 | 14730 | -20% | -44% | 14619 | -28% | -56% | 14369 | -33% | -62% | 16% of 14737 | +345% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16835 | 16802 | -20% | -51% | 16680 | -34% | -60% | 16403 | -39% | -65% | 17% of 16810 | +98% |
| yes | 4749 | 4740 | -12% | -2% | 4720 | -25% | -13% | 4660 | -28% | -24% | 25% of 4743 | +20166% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15999 | 15965 | -18% | -48% | 15853 | -32% | -58% | 15600 | -36% | -63% | 17% of 15976 | +98% |
| yes | 5559 | 5551 | -19% | -13% | 5521 | -32% | -45% | 5437 | -36% | -61% | 24% of 5551 | +17254% |
