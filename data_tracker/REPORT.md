# Coin tracker

Updated 2026-12-22 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15400 (each once, at first sight)
- Scam filter: 10803 pass, 4597 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4262 | 4257 | -17% | -5% | 4240 | -28% | -21% | 4136 | -31% | -33% | 20% of 4257 | +21548% |
| soltracker | 10168 | 10140 | -18% | -51% | 10054 | -31% | -60% | 9643 | -33% | -64% | 16% of 10147 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15400 | 15364 | -17% | -40% | 15263 | -29% | -56% | 14758 | -32% | -62% | 18% of 15375 | +6060% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4597 | 4589 | -12% | -32% | 4554 | -37% | -60% | 4387 | -38% | -65% | 23% of 4593 | +20101% |
| pass | 10803 | 10775 | -19% | -42% | 10709 | -26% | -55% | 10371 | -30% | -60% | 16% of 10782 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11545 | 11516 | -19% | -51% | 11427 | -32% | -61% | 10988 | -34% | -65% | 17% of 11524 | +104% |
| yes | 3855 | 3848 | -10% | -1% | 3836 | -22% | -7% | 3770 | -26% | -14% | 23% of 3851 | +23806% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11112 | 11081 | -17% | -48% | 10997 | -30% | -59% | 10596 | -33% | -63% | 18% of 11092 | +104% |
| yes | 4262 | 4257 | -17% | -5% | 4240 | -28% | -21% | 4136 | -31% | -33% | 20% of 4257 | +21548% |
