# Coin tracker

Updated 2026-12-21 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14837 (each once, at first sight)
- Scam filter: 10424 pass, 4413 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4148 | 4146 | -17% | -4% | 4132 | -28% | -18% | 4049 | -32% | -30% | 20% of 4146 | +22109% |
| soltracker | 9707 | 9683 | -18% | -51% | 9598 | -30% | -60% | 9225 | -32% | -64% | 16% of 9690 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14837 | 14807 | -17% | -39% | 14709 | -29% | -56% | 14260 | -32% | -61% | 18% of 14818 | +6284% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4413 | 4403 | -11% | -31% | 4369 | -37% | -60% | 4209 | -38% | -65% | 23% of 4407 | +20947% |
| pass | 10424 | 10404 | -19% | -41% | 10340 | -26% | -55% | 10051 | -30% | -60% | 16% of 10411 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11057 | 11031 | -19% | -51% | 10941 | -31% | -61% | 10543 | -34% | -65% | 17% of 11039 | +104% |
| yes | 3780 | 3776 | -10% | -1% | 3768 | -22% | -7% | 3717 | -27% | -14% | 23% of 3779 | +24234% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10663 | 10635 | -17% | -48% | 10551 | -30% | -59% | 10185 | -32% | -63% | 18% of 10646 | +104% |
| yes | 4148 | 4146 | -17% | -4% | 4132 | -28% | -18% | 4049 | -32% | -30% | 20% of 4146 | +22109% |
