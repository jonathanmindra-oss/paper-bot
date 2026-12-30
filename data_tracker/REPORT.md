# Coin tracker

Updated 2026-12-30 00:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20127 (each once, at first sight)
- Scam filter: 13741 pass, 6386 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5213 | 5204 | -18% | -10% | 5167 | -31% | -37% | 5082 | -35% | -55% | 23% of 5204 | +18431% |
| soltracker | 14001 | 13972 | -19% | -51% | 13858 | -33% | -60% | 13490 | -37% | -64% | 16% of 13979 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20127 | 20085 | -18% | -44% | 19935 | -32% | -58% | 19485 | -36% | -63% | 18% of 20096 | +4850% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6386 | 6371 | -14% | -40% | 6317 | -40% | -61% | 6141 | -43% | -65% | 23% of 6375 | +14519% |
| pass | 13741 | 13714 | -20% | -44% | 13618 | -28% | -56% | 13344 | -32% | -61% | 16% of 13721 | +364% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15623 | 15588 | -20% | -51% | 15466 | -35% | -61% | 15082 | -38% | -65% | 17% of 15596 | +99% |
| yes | 4504 | 4497 | -11% | -2% | 4469 | -24% | -11% | 4403 | -27% | -20% | 24% of 4500 | +21294% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14888 | 14855 | -18% | -49% | 14742 | -33% | -59% | 14377 | -36% | -63% | 17% of 14866 | +100% |
| yes | 5213 | 5204 | -18% | -10% | 5167 | -31% | -37% | 5082 | -35% | -55% | 23% of 5204 | +18431% |
