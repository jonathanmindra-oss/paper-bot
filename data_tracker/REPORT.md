# Coin tracker

Updated 2026-12-30 05:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20222 (each once, at first sight)
- Scam filter: 13807 pass, 6415 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5240 | 5236 | -18% | -10% | 5202 | -31% | -38% | 5099 | -35% | -56% | 23% of 5236 | +18307% |
| soltracker | 14070 | 14044 | -19% | -51% | 13963 | -33% | -60% | 13571 | -37% | -64% | 16% of 14051 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20222 | 20188 | -18% | -44% | 20074 | -32% | -58% | 19583 | -36% | -63% | 18% of 20199 | +4817% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6415 | 6401 | -14% | -40% | 6368 | -40% | -61% | 6171 | -43% | -65% | 23% of 6405 | +14403% |
| pass | 13807 | 13787 | -20% | -44% | 13706 | -29% | -56% | 13412 | -32% | -61% | 16% of 13794 | +362% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15698 | 15670 | -21% | -51% | 15577 | -35% | -61% | 15165 | -38% | -65% | 17% of 15678 | +99% |
| yes | 4524 | 4518 | -11% | -2% | 4497 | -24% | -11% | 4418 | -27% | -20% | 24% of 4521 | +21162% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14956 | 14926 | -18% | -49% | 14846 | -32% | -59% | 14458 | -36% | -63% | 17% of 14937 | +100% |
| yes | 5240 | 5236 | -18% | -10% | 5202 | -31% | -38% | 5099 | -35% | -56% | 23% of 5236 | +18307% |
