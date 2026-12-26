# Coin tracker

Updated 2026-12-26 02:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17726 (each once, at first sight)
- Scam filter: 12234 pass, 5492 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4733 | 4725 | -17% | -7% | 4690 | -29% | -29% | 4618 | -34% | -45% | 21% of 4725 | +19490% |
| soltracker | 12043 | 12017 | -18% | -51% | 11918 | -32% | -60% | 11568 | -34% | -64% | 16% of 12024 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17726 | 17688 | -17% | -43% | 17558 | -31% | -57% | 17138 | -34% | -62% | 18% of 17699 | +5281% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5492 | 5477 | -13% | -38% | 5441 | -39% | -60% | 5271 | -40% | -65% | 23% of 5481 | +16841% |
| pass | 12234 | 12211 | -19% | -44% | 12117 | -27% | -56% | 11867 | -31% | -61% | 16% of 12218 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13545 | 13514 | -19% | -51% | 13411 | -33% | -61% | 13042 | -36% | -65% | 17% of 13522 | +103% |
| yes | 4181 | 4174 | -10% | -2% | 4147 | -23% | -9% | 4096 | -27% | -18% | 23% of 4177 | +22028% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12967 | 12937 | -17% | -49% | 12842 | -31% | -59% | 12494 | -34% | -63% | 17% of 12948 | +103% |
| yes | 4733 | 4725 | -17% | -7% | 4690 | -29% | -29% | 4618 | -34% | -45% | 21% of 4725 | +19490% |
