# Coin tracker

Updated 2026-12-29 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19566 (each once, at first sight)
- Scam filter: 13399 pass, 6167 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5098 | 5090 | -18% | -10% | 5068 | -31% | -36% | 4965 | -34% | -52% | 22% of 5090 | +18788% |
| soltracker | 13551 | 13538 | -19% | -51% | 13436 | -33% | -60% | 13038 | -36% | -64% | 16% of 13545 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19566 | 19541 | -18% | -43% | 19418 | -32% | -58% | 18926 | -35% | -63% | 18% of 19552 | +4977% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6167 | 6155 | -14% | -40% | 6118 | -40% | -61% | 5931 | -42% | -65% | 23% of 6159 | +14988% |
| pass | 13399 | 13386 | -20% | -44% | 13300 | -28% | -56% | 12995 | -32% | -61% | 16% of 13393 | +371% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15146 | 15132 | -20% | -51% | 15025 | -34% | -61% | 14599 | -38% | -65% | 17% of 15140 | +100% |
| yes | 4420 | 4409 | -11% | -2% | 4393 | -24% | -10% | 4327 | -27% | -20% | 24% of 4412 | +21660% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14442 | 14425 | -18% | -49% | 14324 | -32% | -59% | 13935 | -35% | -63% | 17% of 14436 | +100% |
| yes | 5098 | 5090 | -18% | -10% | 5068 | -31% | -36% | 4965 | -34% | -52% | 22% of 5090 | +18788% |
