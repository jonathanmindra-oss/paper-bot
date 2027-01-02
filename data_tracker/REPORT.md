# Coin tracker

Updated 2027-01-02 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21804 (each once, at first sight)
- Scam filter: 14914 pass, 6890 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5619 | 5610 | -19% | -13% | 5564 | -32% | -45% | 5483 | -36% | -62% | 24% of 5610 | +17122% |
| soltracker | 15293 | 15261 | -19% | -50% | 15135 | -33% | -59% | 14824 | -37% | -64% | 15% of 15268 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21804 | 21759 | -18% | -43% | 21593 | -32% | -57% | 21203 | -36% | -63% | 18% of 21770 | +4484% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6890 | 6877 | -15% | -40% | 6826 | -40% | -60% | 6727 | -43% | -65% | 23% of 6881 | +13442% |
| pass | 14914 | 14882 | -20% | -44% | 14767 | -28% | -56% | 14476 | -33% | -62% | 16% of 14889 | +342% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17011 | 16978 | -20% | -51% | 16843 | -34% | -60% | 16507 | -39% | -64% | 16% of 16986 | +98% |
| yes | 4793 | 4781 | -11% | -2% | 4750 | -25% | -13% | 4696 | -28% | -25% | 25% of 4784 | +20039% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16159 | 16123 | -18% | -48% | 16003 | -32% | -58% | 15694 | -36% | -63% | 17% of 16134 | +98% |
| yes | 5619 | 5610 | -19% | -13% | 5564 | -32% | -45% | 5483 | -36% | -62% | 24% of 5610 | +17122% |
