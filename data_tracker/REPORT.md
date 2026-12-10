# Coin tracker

Updated 2026-12-10 03:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8089 (each once, at first sight)
- Scam filter: 5930 pass, 2159 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2799 | 2795 | -13% | -1% | 2755 | -21% | -5% | 2674 | -24% | -10% | 14% of 2795 | +33118% |
| soltracker | 4236 | 4203 | -17% | -49% | 4093 | -29% | -59% | 3790 | -41% | -64% | 15% of 4206 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8089 | 8049 | -14% | -20% | 7902 | -26% | -48% | 7523 | -33% | -55% | 18% of 8056 | +11607% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2159 | 2148 | -6% | -4% | 2112 | -32% | -38% | 2012 | -34% | -52% | 22% of 2149 | +43210% |
| pass | 5930 | 5901 | -17% | -27% | 5790 | -23% | -49% | 5511 | -33% | -55% | 16% of 5907 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5245 | 5209 | -18% | -48% | 5085 | -30% | -59% | 4760 | -40% | -64% | 17% of 5213 | +100% |
| yes | 2844 | 2840 | -8% | -0% | 2817 | -17% | -3% | 2763 | -22% | -8% | 19% of 2843 | +32388% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5264 | 5228 | -15% | -40% | 5121 | -28% | -56% | 4835 | -39% | -61% | 19% of 5235 | +98% |
| yes | 2799 | 2795 | -13% | -1% | 2755 | -21% | -5% | 2674 | -24% | -10% | 14% of 2795 | +33118% |
