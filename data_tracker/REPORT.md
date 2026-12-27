# Coin tracker

Updated 2026-12-27 05:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18408 (each once, at first sight)
- Scam filter: 12680 pass, 5728 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4868 | 4864 | -18% | -8% | 4830 | -30% | -32% | 4750 | -34% | -47% | 22% of 4864 | +18927% |
| soltracker | 12604 | 12579 | -19% | -51% | 12488 | -33% | -60% | 12097 | -35% | -64% | 16% of 12586 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18408 | 18376 | -18% | -43% | 18254 | -31% | -57% | 17792 | -34% | -63% | 18% of 18387 | +5082% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5728 | 5714 | -14% | -39% | 5678 | -39% | -61% | 5519 | -41% | -65% | 23% of 5718 | +16142% |
| pass | 12680 | 12662 | -20% | -44% | 12576 | -28% | -56% | 12273 | -31% | -61% | 16% of 12669 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14143 | 14117 | -20% | -51% | 14014 | -34% | -61% | 13600 | -37% | -65% | 17% of 14125 | +102% |
| yes | 4265 | 4259 | -11% | -2% | 4240 | -23% | -9% | 4192 | -27% | -19% | 24% of 4262 | +21547% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13514 | 13486 | -18% | -49% | 13398 | -32% | -59% | 13016 | -35% | -63% | 17% of 13497 | +102% |
| yes | 4868 | 4864 | -18% | -8% | 4830 | -30% | -32% | 4750 | -34% | -47% | 22% of 4864 | +18927% |
