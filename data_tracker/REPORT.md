# Coin tracker

Updated 2026-12-18 01:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12860 (each once, at first sight)
- Scam filter: 9159 pass, 3701 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3799 | 3794 | -16% | -3% | 3750 | -27% | -14% | 3678 | -31% | -23% | 19% of 3794 | +24352% |
| soltracker | 8058 | 8021 | -19% | -51% | 7894 | -30% | -61% | 7550 | -36% | -65% | 16% of 8028 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12860 | 12814 | -17% | -37% | 12645 | -29% | -56% | 12234 | -34% | -61% | 18% of 12825 | +7293% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3701 | 3685 | -12% | -28% | 3646 | -38% | -60% | 3501 | -41% | -65% | 23% of 3689 | +25075% |
| pass | 9159 | 9129 | -19% | -39% | 8999 | -25% | -55% | 8733 | -31% | -60% | 16% of 9136 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9305 | 9266 | -20% | -51% | 9133 | -31% | -61% | 8774 | -37% | -65% | 17% of 9274 | +104% |
| yes | 3555 | 3548 | -10% | -1% | 3512 | -21% | -6% | 3460 | -26% | -12% | 22% of 3551 | +25994% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9035 | 8994 | -17% | -48% | 8869 | -29% | -59% | 8530 | -35% | -63% | 18% of 9005 | +103% |
| yes | 3799 | 3794 | -16% | -3% | 3750 | -27% | -14% | 3678 | -31% | -23% | 19% of 3794 | +24352% |
