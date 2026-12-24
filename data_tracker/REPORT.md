# Coin tracker

Updated 2026-12-24 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16804 (each once, at first sight)
- Scam filter: 11667 pass, 5137 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4549 | 4541 | -17% | -6% | 4524 | -29% | -26% | 4413 | -33% | -40% | 21% of 4541 | +20202% |
| soltracker | 11298 | 11283 | -18% | -51% | 11197 | -31% | -60% | 10753 | -33% | -64% | 16% of 11290 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16804 | 16777 | -17% | -42% | 16676 | -30% | -57% | 16125 | -33% | -62% | 18% of 16788 | +5556% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5137 | 5130 | -13% | -37% | 5085 | -38% | -60% | 4859 | -39% | -65% | 23% of 5134 | +18013% |
| pass | 11667 | 11647 | -19% | -43% | 11591 | -26% | -56% | 11266 | -30% | -61% | 16% of 11654 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12749 | 12732 | -19% | -51% | 12642 | -32% | -61% | 12168 | -35% | -65% | 17% of 12740 | +105% |
| yes | 4055 | 4045 | -10% | -1% | 4034 | -23% | -8% | 3957 | -26% | -17% | 23% of 4048 | +22642% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12229 | 12210 | -17% | -49% | 12126 | -30% | -59% | 11686 | -33% | -63% | 17% of 12221 | +105% |
| yes | 4549 | 4541 | -17% | -6% | 4524 | -29% | -26% | 4413 | -33% | -40% | 21% of 4541 | +20202% |
