# Coin tracker

Updated 2026-12-10 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8205 (each once, at first sight)
- Scam filter: 6023 pass, 2182 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2821 | 2816 | -13% | -1% | 2796 | -20% | -6% | 2694 | -24% | -10% | 15% of 2816 | +32636% |
| soltracker | 4331 | 4311 | -17% | -49% | 4218 | -29% | -59% | 3868 | -40% | -64% | 15% of 4314 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8205 | 8176 | -14% | -20% | 8065 | -25% | -48% | 7619 | -33% | -55% | 18% of 8183 | +11375% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2182 | 2177 | -6% | -4% | 2151 | -32% | -39% | 2040 | -33% | -53% | 22% of 2178 | +42429% |
| pass | 6023 | 5999 | -17% | -28% | 5914 | -23% | -50% | 5579 | -34% | -55% | 16% of 6005 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5347 | 5325 | -18% | -48% | 5224 | -30% | -59% | 4843 | -40% | -64% | 17% of 5329 | +100% |
| yes | 2858 | 2851 | -8% | -0% | 2841 | -18% | -3% | 2776 | -22% | -8% | 19% of 2854 | +32115% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5358 | 5334 | -15% | -41% | 5243 | -28% | -56% | 4911 | -39% | -61% | 19% of 5341 | +98% |
| yes | 2821 | 2816 | -13% | -1% | 2796 | -20% | -6% | 2694 | -24% | -10% | 15% of 2816 | +32636% |
