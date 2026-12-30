# Coin tracker

Updated 2026-12-30 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20167 (each once, at first sight)
- Scam filter: 13768 pass, 6399 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5221 | 5216 | -18% | -10% | 5182 | -31% | -38% | 5087 | -35% | -56% | 23% of 5216 | +18377% |
| soltracker | 14033 | 14002 | -19% | -51% | 13898 | -33% | -60% | 13527 | -37% | -64% | 16% of 14009 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20167 | 20127 | -18% | -44% | 19989 | -32% | -58% | 19527 | -36% | -63% | 18% of 20138 | +4837% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6399 | 6383 | -14% | -40% | 6341 | -40% | -61% | 6154 | -43% | -65% | 23% of 6387 | +14464% |
| pass | 13768 | 13744 | -20% | -44% | 13648 | -29% | -56% | 13373 | -32% | -61% | 16% of 13751 | +363% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15655 | 15623 | -21% | -51% | 15509 | -35% | -61% | 15120 | -38% | -65% | 17% of 15631 | +99% |
| yes | 4512 | 4504 | -11% | -2% | 4480 | -24% | -11% | 4407 | -28% | -20% | 24% of 4507 | +21242% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14920 | 14885 | -18% | -49% | 14781 | -33% | -59% | 14414 | -36% | -63% | 17% of 14896 | +100% |
| yes | 5221 | 5216 | -18% | -10% | 5182 | -31% | -38% | 5087 | -35% | -56% | 23% of 5216 | +18377% |
