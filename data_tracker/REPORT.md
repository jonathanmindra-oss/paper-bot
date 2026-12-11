# Coin tracker

Updated 2026-12-11 08:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8846 (each once, at first sight)
- Scam filter: 6516 pass, 2330 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2989 | 2983 | -14% | -2% | 2958 | -22% | -7% | 2817 | -24% | -12% | 15% of 2983 | +30852% |
| soltracker | 4819 | 4799 | -17% | -49% | 4714 | -29% | -60% | 4316 | -32% | -64% | 15% of 4802 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8846 | 8817 | -15% | -24% | 8709 | -26% | -51% | 8182 | -30% | -56% | 18% of 8824 | +10541% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2330 | 2322 | -7% | -6% | 2291 | -34% | -45% | 2177 | -34% | -56% | 22% of 2323 | +39843% |
| pass | 6516 | 6495 | -18% | -31% | 6418 | -24% | -51% | 6005 | -28% | -56% | 16% of 6501 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5882 | 5861 | -18% | -48% | 5767 | -30% | -60% | 5330 | -33% | -64% | 17% of 5865 | +100% |
| yes | 2964 | 2956 | -8% | -1% | 2942 | -18% | -4% | 2852 | -22% | -9% | 20% of 2959 | +31015% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5831 | 5808 | -15% | -42% | 5725 | -29% | -57% | 5339 | -32% | -62% | 19% of 5815 | +98% |
| yes | 2989 | 2983 | -14% | -2% | 2958 | -22% | -7% | 2817 | -24% | -12% | 15% of 2983 | +30852% |
