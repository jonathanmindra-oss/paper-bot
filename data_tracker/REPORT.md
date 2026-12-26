# Coin tracker

Updated 2026-12-26 03:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17745 (each once, at first sight)
- Scam filter: 12245 pass, 5500 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4737 | 4733 | -17% | -7% | 4698 | -29% | -29% | 4620 | -34% | -45% | 21% of 4733 | +19457% |
| soltracker | 12058 | 12036 | -18% | -51% | 11944 | -32% | -60% | 11588 | -34% | -64% | 16% of 12043 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17745 | 17715 | -17% | -43% | 17591 | -31% | -57% | 17160 | -34% | -62% | 18% of 17726 | +5271% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5500 | 5488 | -13% | -38% | 5452 | -39% | -60% | 5279 | -40% | -65% | 23% of 5492 | +16808% |
| pass | 12245 | 12227 | -19% | -44% | 12139 | -27% | -56% | 11881 | -31% | -61% | 16% of 12234 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13560 | 13537 | -20% | -51% | 13438 | -33% | -61% | 13062 | -36% | -65% | 17% of 13545 | +103% |
| yes | 4185 | 4178 | -10% | -2% | 4153 | -23% | -9% | 4098 | -27% | -18% | 23% of 4181 | +21996% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12982 | 12956 | -17% | -49% | 12867 | -31% | -59% | 12514 | -34% | -63% | 17% of 12967 | +103% |
| yes | 4737 | 4733 | -17% | -7% | 4698 | -29% | -29% | 4620 | -34% | -45% | 21% of 4733 | +19457% |
