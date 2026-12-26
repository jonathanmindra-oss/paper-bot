# Coin tracker

Updated 2026-12-26 02:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17727 (each once, at first sight)
- Scam filter: 12235 pass, 5492 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4734 | 4726 | -17% | -7% | 4691 | -29% | -29% | 4619 | -34% | -45% | 21% of 4726 | +19486% |
| soltracker | 12043 | 12017 | -18% | -51% | 11930 | -32% | -60% | 11579 | -34% | -64% | 16% of 12024 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17727 | 17689 | -17% | -43% | 17571 | -31% | -57% | 17150 | -34% | -62% | 18% of 17700 | +5277% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5492 | 5477 | -13% | -38% | 5445 | -39% | -60% | 5277 | -40% | -65% | 23% of 5481 | +16829% |
| pass | 12235 | 12212 | -19% | -44% | 12126 | -27% | -56% | 11873 | -31% | -61% | 16% of 12219 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13545 | 13514 | -19% | -51% | 13423 | -33% | -61% | 13053 | -36% | -65% | 17% of 13522 | +103% |
| yes | 4182 | 4175 | -10% | -2% | 4148 | -23% | -9% | 4097 | -27% | -18% | 23% of 4178 | +22023% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12967 | 12937 | -17% | -49% | 12854 | -31% | -59% | 12505 | -34% | -63% | 17% of 12948 | +103% |
| yes | 4734 | 4726 | -17% | -7% | 4691 | -29% | -29% | 4619 | -34% | -45% | 21% of 4726 | +19486% |
