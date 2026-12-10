# Coin tracker

Updated 2026-12-10 02:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8056 (each once, at first sight)
- Scam filter: 5907 pass, 2149 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2795 | 2783 | -13% | -1% | 2753 | -21% | -5% | 2671 | -24% | -10% | 14% of 2783 | +33142% |
| soltracker | 4206 | 4178 | -16% | -49% | 4082 | -29% | -60% | 3764 | -40% | -64% | 15% of 4181 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8056 | 8014 | -14% | -20% | 7889 | -26% | -48% | 7494 | -33% | -54% | 18% of 8021 | +11626% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2149 | 2138 | -6% | -4% | 2108 | -32% | -38% | 1999 | -34% | -52% | 22% of 2139 | +43292% |
| pass | 5907 | 5876 | -17% | -27% | 5781 | -23% | -49% | 5495 | -33% | -55% | 16% of 5882 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5213 | 5180 | -17% | -47% | 5073 | -30% | -59% | 4734 | -40% | -64% | 17% of 5184 | +100% |
| yes | 2843 | 2834 | -8% | -0% | 2816 | -17% | -3% | 2760 | -22% | -8% | 19% of 2837 | +32400% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5235 | 5205 | -15% | -40% | 5110 | -28% | -56% | 4809 | -39% | -61% | 20% of 5212 | +98% |
| yes | 2795 | 2783 | -13% | -1% | 2753 | -21% | -5% | 2671 | -24% | -10% | 14% of 2783 | +33142% |
