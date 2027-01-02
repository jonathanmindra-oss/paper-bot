# Coin tracker

Updated 2027-01-02 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21847 (each once, at first sight)
- Scam filter: 14943 pass, 6904 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5629 | 5621 | -18% | -13% | 5583 | -32% | -45% | 5489 | -36% | -62% | 24% of 5621 | +17064% |
| soltracker | 15327 | 15298 | -19% | -50% | 15181 | -33% | -59% | 14854 | -37% | -64% | 15% of 15305 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21847 | 21807 | -18% | -43% | 21656 | -32% | -57% | 21238 | -36% | -63% | 18% of 21818 | +4471% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6904 | 6892 | -15% | -40% | 6846 | -40% | -60% | 6742 | -43% | -65% | 23% of 6896 | +13403% |
| pass | 14943 | 14915 | -20% | -44% | 14810 | -28% | -56% | 14496 | -33% | -62% | 16% of 14922 | +342% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17045 | 17015 | -20% | -51% | 16893 | -34% | -60% | 16539 | -39% | -64% | 16% of 17023 | +98% |
| yes | 4802 | 4792 | -11% | -2% | 4763 | -25% | -13% | 4699 | -28% | -25% | 25% of 4795 | +19985% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16192 | 16160 | -18% | -48% | 16047 | -32% | -58% | 15723 | -36% | -63% | 17% of 16171 | +98% |
| yes | 5629 | 5621 | -18% | -13% | 5583 | -32% | -45% | 5489 | -36% | -62% | 24% of 5621 | +17064% |
