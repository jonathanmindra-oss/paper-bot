# Coin tracker

Updated 2026-12-10 17:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8397 (each once, at first sight)
- Scam filter: 6169 pass, 2228 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2863 | 2854 | -13% | -1% | 2827 | -20% | -6% | 2730 | -24% | -11% | 15% of 2854 | +32279% |
| soltracker | 4484 | 4457 | -17% | -49% | 4354 | -29% | -59% | 4016 | -32% | -64% | 15% of 4460 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8397 | 8358 | -15% | -22% | 8230 | -25% | -49% | 7801 | -29% | -55% | 18% of 8365 | +11149% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2228 | 2215 | -6% | -4% | 2186 | -33% | -40% | 2082 | -33% | -54% | 22% of 2216 | +41752% |
| pass | 6169 | 6143 | -18% | -29% | 6044 | -23% | -50% | 5719 | -28% | -55% | 16% of 6149 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5512 | 5481 | -18% | -48% | 5371 | -30% | -59% | 5002 | -33% | -64% | 17% of 5485 | +100% |
| yes | 2885 | 2877 | -8% | -1% | 2859 | -17% | -3% | 2799 | -22% | -8% | 19% of 2880 | +31914% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5508 | 5478 | -15% | -41% | 5377 | -28% | -56% | 5045 | -32% | -61% | 19% of 5485 | +98% |
| yes | 2863 | 2854 | -13% | -1% | 2827 | -20% | -6% | 2730 | -24% | -11% | 15% of 2854 | +32279% |
