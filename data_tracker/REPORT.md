# Coin tracker

Updated 2026-12-22 23:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15777 (each once, at first sight)
- Scam filter: 11036 pass, 4741 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4348 | 4334 | -17% | -5% | 4290 | -28% | -21% | 4204 | -32% | -35% | 21% of 4334 | +21298% |
| soltracker | 10464 | 10433 | -18% | -51% | 10307 | -30% | -60% | 9933 | -33% | -64% | 16% of 10440 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15777 | 15729 | -17% | -41% | 15561 | -29% | -56% | 15110 | -33% | -62% | 18% of 15740 | +5947% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4741 | 4724 | -12% | -35% | 4660 | -37% | -60% | 4500 | -39% | -65% | 23% of 4728 | +19647% |
| pass | 11036 | 11005 | -19% | -42% | 10901 | -25% | -55% | 10610 | -30% | -61% | 16% of 11012 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11858 | 11824 | -19% | -51% | 11693 | -31% | -61% | 11299 | -35% | -65% | 17% of 11832 | +105% |
| yes | 3919 | 3905 | -10% | -1% | 3868 | -22% | -7% | 3811 | -26% | -15% | 23% of 3908 | +23609% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11403 | 11369 | -17% | -48% | 11245 | -29% | -59% | 10880 | -33% | -63% | 17% of 11380 | +105% |
| yes | 4348 | 4334 | -17% | -5% | 4290 | -28% | -21% | 4204 | -32% | -35% | 21% of 4334 | +21298% |
