# Coin tracker

Updated 2026-12-29 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19963 (each once, at first sight)
- Scam filter: 13634 pass, 6329 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5175 | 5164 | -18% | -10% | 5134 | -31% | -37% | 5043 | -35% | -54% | 22% of 5164 | +18548% |
| soltracker | 13874 | 13828 | -19% | -51% | 13702 | -33% | -60% | 13363 | -36% | -64% | 16% of 13835 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19963 | 19902 | -18% | -43% | 19749 | -32% | -58% | 19323 | -35% | -63% | 18% of 19913 | +4895% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6329 | 6302 | -14% | -40% | 6239 | -40% | -61% | 6089 | -43% | -65% | 23% of 6306 | +14699% |
| pass | 13634 | 13600 | -20% | -44% | 13510 | -28% | -56% | 13234 | -32% | -61% | 16% of 13607 | +366% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15485 | 15435 | -20% | -51% | 15306 | -34% | -61% | 14945 | -38% | -65% | 17% of 15443 | +100% |
| yes | 4478 | 4467 | -11% | -2% | 4443 | -24% | -11% | 4378 | -27% | -20% | 24% of 4470 | +21418% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14762 | 14712 | -18% | -49% | 14589 | -32% | -59% | 14254 | -36% | -63% | 17% of 14723 | +100% |
| yes | 5175 | 5164 | -18% | -10% | 5134 | -31% | -37% | 5043 | -35% | -54% | 22% of 5164 | +18548% |
