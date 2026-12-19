# Coin tracker

Updated 2026-12-19 11:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13617 (each once, at first sight)
- Scam filter: 9647 pass, 3970 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3941 | 3941 | -16% | -3% | 3928 | -27% | -15% | 3840 | -32% | -27% | 19% of 3941 | +23253% |
| soltracker | 8681 | 8663 | -19% | -51% | 8589 | -31% | -60% | 8248 | -37% | -65% | 16% of 8670 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13617 | 13595 | -17% | -38% | 13508 | -29% | -56% | 13084 | -35% | -61% | 18% of 13606 | +6832% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3970 | 3961 | -12% | -29% | 3923 | -39% | -60% | 3774 | -42% | -65% | 23% of 3965 | +23310% |
| pass | 9647 | 9634 | -19% | -40% | 9585 | -25% | -55% | 9310 | -32% | -60% | 16% of 9641 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9969 | 9950 | -20% | -51% | 9874 | -32% | -61% | 9507 | -38% | -65% | 17% of 9958 | +102% |
| yes | 3648 | 3645 | -9% | -1% | 3634 | -22% | -6% | 3577 | -26% | -13% | 22% of 3648 | +25125% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9650 | 9628 | -17% | -48% | 9554 | -30% | -59% | 9218 | -36% | -63% | 18% of 9639 | +102% |
| yes | 3941 | 3941 | -16% | -3% | 3928 | -27% | -15% | 3840 | -32% | -27% | 19% of 3941 | +23253% |
