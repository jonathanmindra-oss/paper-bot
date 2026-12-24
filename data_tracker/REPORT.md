# Coin tracker

Updated 2026-12-24 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16964 (each once, at first sight)
- Scam filter: 11761 pass, 5203 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4578 | 4570 | -17% | -6% | 4541 | -29% | -26% | 4446 | -33% | -41% | 21% of 4570 | +20127% |
| soltracker | 11429 | 11399 | -18% | -51% | 11275 | -31% | -60% | 10886 | -33% | -64% | 16% of 11406 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16964 | 16922 | -17% | -42% | 16769 | -30% | -57% | 16290 | -33% | -62% | 18% of 16933 | +5526% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5203 | 5189 | -13% | -38% | 5127 | -38% | -60% | 4930 | -39% | -65% | 23% of 5193 | +17867% |
| pass | 11761 | 11733 | -19% | -43% | 11642 | -26% | -56% | 11360 | -30% | -61% | 16% of 11740 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12890 | 12856 | -19% | -51% | 12724 | -32% | -61% | 12309 | -35% | -65% | 17% of 12864 | +105% |
| yes | 4074 | 4066 | -10% | -2% | 4045 | -23% | -8% | 3981 | -26% | -17% | 23% of 4069 | +22581% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12360 | 12326 | -17% | -49% | 12202 | -30% | -59% | 11818 | -33% | -63% | 17% of 12337 | +105% |
| yes | 4578 | 4570 | -17% | -6% | 4541 | -29% | -26% | 4446 | -33% | -41% | 21% of 4570 | +20127% |
