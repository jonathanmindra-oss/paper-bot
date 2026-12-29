# Coin tracker

Updated 2026-12-29 14:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19800 (each once, at first sight)
- Scam filter: 13538 pass, 6262 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5141 | 5136 | -18% | -10% | 5114 | -31% | -37% | 5002 | -34% | -53% | 22% of 5136 | +18620% |
| soltracker | 13742 | 13710 | -19% | -51% | 13628 | -33% | -60% | 13239 | -36% | -64% | 16% of 13717 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19800 | 19759 | -18% | -43% | 19655 | -32% | -58% | 19163 | -35% | -63% | 18% of 19770 | +4918% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6262 | 6242 | -14% | -40% | 6202 | -40% | -61% | 6018 | -43% | -65% | 23% of 6246 | +14786% |
| pass | 13538 | 13517 | -20% | -44% | 13453 | -28% | -56% | 13145 | -32% | -61% | 16% of 13524 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15349 | 15314 | -20% | -51% | 15225 | -34% | -61% | 14809 | -38% | -65% | 17% of 15322 | +100% |
| yes | 4451 | 4445 | -11% | -2% | 4430 | -24% | -11% | 4354 | -27% | -20% | 24% of 4448 | +21480% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14633 | 14597 | -18% | -49% | 14515 | -32% | -59% | 14135 | -36% | -63% | 17% of 14608 | +100% |
| yes | 5141 | 5136 | -18% | -10% | 5114 | -31% | -37% | 5002 | -34% | -53% | 22% of 5136 | +18620% |
