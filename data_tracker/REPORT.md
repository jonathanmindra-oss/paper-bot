# Coin tracker

Updated 2026-12-23 16:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16203 (each once, at first sight)
- Scam filter: 11309 pass, 4894 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4431 | 4425 | -17% | -5% | 4399 | -29% | -24% | 4286 | -32% | -37% | 20% of 4425 | +20773% |
| soltracker | 10809 | 10770 | -18% | -51% | 10672 | -31% | -60% | 10291 | -33% | -64% | 16% of 10777 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16203 | 16154 | -17% | -41% | 16030 | -30% | -57% | 15542 | -33% | -62% | 18% of 16165 | +5775% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4894 | 4869 | -12% | -36% | 4825 | -38% | -60% | 4652 | -39% | -65% | 23% of 4873 | +18978% |
| pass | 11309 | 11285 | -19% | -43% | 11205 | -26% | -56% | 10890 | -30% | -61% | 16% of 11292 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12231 | 12189 | -19% | -51% | 12082 | -32% | -61% | 11675 | -35% | -65% | 17% of 12197 | +105% |
| yes | 3972 | 3965 | -10% | -1% | 3948 | -23% | -8% | 3867 | -26% | -15% | 23% of 3968 | +23133% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11746 | 11703 | -17% | -48% | 11605 | -30% | -59% | 11230 | -33% | -63% | 17% of 11714 | +104% |
| yes | 4431 | 4425 | -17% | -5% | 4399 | -29% | -24% | 4286 | -32% | -37% | 20% of 4425 | +20773% |
