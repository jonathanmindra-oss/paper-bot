# Coin tracker

Updated 2026-12-29 10:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19697 (each once, at first sight)
- Scam filter: 13476 pass, 6221 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5121 | 5116 | -18% | -10% | 5098 | -31% | -37% | 4988 | -34% | -52% | 22% of 5116 | +18678% |
| soltracker | 13659 | 13636 | -19% | -51% | 13560 | -33% | -60% | 13147 | -36% | -64% | 16% of 13643 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19697 | 19665 | -18% | -43% | 19571 | -32% | -58% | 19058 | -35% | -63% | 18% of 19676 | +4939% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6221 | 6209 | -14% | -40% | 6167 | -40% | -61% | 5985 | -42% | -65% | 23% of 6213 | +14870% |
| pass | 13476 | 13456 | -20% | -44% | 13404 | -28% | -56% | 13073 | -32% | -62% | 16% of 13463 | +369% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15258 | 15233 | -20% | -51% | 15154 | -34% | -61% | 14712 | -38% | -65% | 17% of 15241 | +100% |
| yes | 4439 | 4432 | -11% | -2% | 4417 | -24% | -11% | 4346 | -27% | -20% | 24% of 4435 | +21543% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14550 | 14523 | -18% | -49% | 14447 | -32% | -59% | 14044 | -36% | -63% | 17% of 14534 | +100% |
| yes | 5121 | 5116 | -18% | -10% | 5098 | -31% | -37% | 4988 | -34% | -52% | 22% of 5116 | +18678% |
