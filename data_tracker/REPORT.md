# Coin tracker

Updated 2026-12-24 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16905 (each once, at first sight)
- Scam filter: 11724 pass, 5181 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4566 | 4558 | -17% | -6% | 4530 | -29% | -26% | 4434 | -33% | -40% | 21% of 4558 | +20176% |
| soltracker | 11382 | 11347 | -18% | -51% | 11251 | -31% | -60% | 10843 | -33% | -64% | 16% of 11354 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16905 | 16858 | -17% | -42% | 16735 | -30% | -57% | 16236 | -33% | -62% | 18% of 16869 | +5536% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5181 | 5165 | -13% | -38% | 5110 | -38% | -60% | 4909 | -40% | -65% | 23% of 5169 | +17925% |
| pass | 11724 | 11693 | -19% | -43% | 11625 | -26% | -56% | 11327 | -30% | -61% | 16% of 11700 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12838 | 12802 | -19% | -51% | 12697 | -32% | -61% | 12265 | -35% | -65% | 17% of 12810 | +105% |
| yes | 4067 | 4056 | -10% | -1% | 4038 | -23% | -8% | 3971 | -26% | -17% | 23% of 4059 | +22620% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12313 | 12274 | -17% | -49% | 12179 | -30% | -59% | 11776 | -33% | -63% | 17% of 12285 | +104% |
| yes | 4566 | 4558 | -17% | -6% | 4530 | -29% | -26% | 4434 | -33% | -40% | 21% of 4558 | +20176% |
