# Coin tracker

Updated 2026-12-10 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8190 (each once, at first sight)
- Scam filter: 6012 pass, 2178 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2819 | 2815 | -13% | -1% | 2796 | -20% | -6% | 2693 | -24% | -10% | 15% of 2815 | +32636% |
| soltracker | 4318 | 4298 | -17% | -49% | 4204 | -29% | -59% | 3857 | -40% | -64% | 15% of 4301 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8190 | 8162 | -14% | -20% | 8051 | -25% | -48% | 7607 | -33% | -55% | 18% of 8169 | +11395% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2178 | 2174 | -6% | -4% | 2148 | -32% | -39% | 2038 | -33% | -53% | 22% of 2175 | +42488% |
| pass | 6012 | 5988 | -17% | -28% | 5903 | -23% | -49% | 5569 | -33% | -55% | 16% of 5994 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5333 | 5312 | -18% | -48% | 5210 | -30% | -59% | 4832 | -40% | -64% | 17% of 5316 | +100% |
| yes | 2857 | 2850 | -8% | -0% | 2841 | -18% | -3% | 2775 | -22% | -8% | 19% of 2853 | +32115% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5345 | 5321 | -15% | -41% | 5229 | -28% | -56% | 4900 | -39% | -61% | 19% of 5328 | +98% |
| yes | 2819 | 2815 | -13% | -1% | 2796 | -20% | -6% | 2693 | -24% | -10% | 15% of 2815 | +32636% |
