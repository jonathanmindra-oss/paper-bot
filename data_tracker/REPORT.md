# Coin tracker

Updated 2027-01-02 05:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21888 (each once, at first sight)
- Scam filter: 14970 pass, 6918 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5635 | 5632 | -18% | -13% | 5596 | -32% | -45% | 5496 | -36% | -62% | 24% of 5632 | +17025% |
| soltracker | 15363 | 15336 | -19% | -50% | 15225 | -33% | -59% | 14873 | -37% | -64% | 15% of 15343 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21888 | 21855 | -18% | -43% | 21711 | -32% | -57% | 21264 | -36% | -63% | 18% of 21866 | +4460% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6918 | 6906 | -15% | -40% | 6859 | -40% | -60% | 6756 | -43% | -65% | 23% of 6910 | +13377% |
| pass | 14970 | 14949 | -20% | -44% | 14852 | -28% | -56% | 14508 | -33% | -62% | 17% of 14956 | +341% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17082 | 17055 | -20% | -51% | 16940 | -34% | -60% | 16561 | -38% | -64% | 16% of 17063 | +98% |
| yes | 4806 | 4800 | -11% | -2% | 4771 | -25% | -13% | 4703 | -28% | -25% | 26% of 4803 | +19952% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16227 | 16197 | -18% | -48% | 16089 | -32% | -58% | 15742 | -36% | -63% | 17% of 16208 | +98% |
| yes | 5635 | 5632 | -18% | -13% | 5596 | -32% | -45% | 5496 | -36% | -62% | 24% of 5632 | +17025% |
