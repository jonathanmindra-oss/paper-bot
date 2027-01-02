# Coin tracker

Updated 2027-01-02 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21874 (each once, at first sight)
- Scam filter: 14962 pass, 6912 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5633 | 5630 | -19% | -13% | 5594 | -32% | -45% | 5494 | -36% | -62% | 24% of 5630 | +17030% |
| soltracker | 15350 | 15328 | -19% | -50% | 15225 | -33% | -59% | 14873 | -37% | -64% | 15% of 15335 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21874 | 21845 | -18% | -43% | 21709 | -32% | -57% | 21262 | -36% | -63% | 18% of 21856 | +4460% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6912 | 6904 | -15% | -40% | 6859 | -40% | -60% | 6756 | -43% | -65% | 23% of 6908 | +13377% |
| pass | 14962 | 14941 | -20% | -44% | 14850 | -28% | -56% | 14506 | -33% | -62% | 17% of 14948 | +341% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17069 | 17046 | -20% | -51% | 16939 | -34% | -60% | 16560 | -38% | -64% | 17% of 17054 | +98% |
| yes | 4805 | 4799 | -11% | -2% | 4770 | -25% | -13% | 4702 | -28% | -25% | 26% of 4802 | +19956% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16215 | 16189 | -18% | -48% | 16089 | -32% | -58% | 15742 | -36% | -63% | 17% of 16200 | +98% |
| yes | 5633 | 5630 | -19% | -13% | 5594 | -32% | -45% | 5494 | -36% | -62% | 24% of 5630 | +17030% |
