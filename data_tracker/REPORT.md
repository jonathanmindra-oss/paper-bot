# Coin tracker

Updated 2026-12-27 04:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18385 (each once, at first sight)
- Scam filter: 12667 pass, 5718 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4862 | 4854 | -18% | -8% | 4821 | -30% | -32% | 4743 | -34% | -47% | 22% of 4854 | +18963% |
| soltracker | 12586 | 12561 | -19% | -51% | 12465 | -33% | -60% | 12071 | -35% | -64% | 16% of 12568 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18385 | 18350 | -18% | -43% | 18222 | -31% | -57% | 17759 | -34% | -62% | 18% of 18361 | +5091% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5718 | 5706 | -14% | -39% | 5670 | -39% | -61% | 5504 | -41% | -65% | 23% of 5710 | +16165% |
| pass | 12667 | 12644 | -20% | -44% | 12552 | -28% | -56% | 12255 | -31% | -61% | 16% of 12651 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14123 | 14095 | -20% | -51% | 13987 | -34% | -61% | 13572 | -37% | -65% | 17% of 14103 | +102% |
| yes | 4262 | 4255 | -11% | -2% | 4235 | -23% | -9% | 4187 | -27% | -19% | 24% of 4258 | +21572% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13497 | 13470 | -18% | -49% | 13375 | -32% | -59% | 12990 | -35% | -63% | 17% of 13481 | +102% |
| yes | 4862 | 4854 | -18% | -8% | 4821 | -30% | -32% | 4743 | -34% | -47% | 22% of 4854 | +18963% |
