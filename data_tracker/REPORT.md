# Coin tracker

Updated 2026-12-18 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12845 (each once, at first sight)
- Scam filter: 9149 pass, 3696 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3796 | 3793 | -16% | -3% | 3750 | -27% | -14% | 3676 | -31% | -23% | 19% of 3793 | +24352% |
| soltracker | 8046 | 8010 | -19% | -51% | 7894 | -30% | -61% | 7547 | -36% | -65% | 16% of 8017 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12845 | 12802 | -17% | -37% | 12645 | -29% | -56% | 12229 | -34% | -61% | 18% of 12813 | +7293% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3696 | 3682 | -12% | -28% | 3646 | -38% | -60% | 3500 | -41% | -65% | 23% of 3686 | +25075% |
| pass | 9149 | 9120 | -19% | -39% | 8999 | -25% | -55% | 8729 | -31% | -60% | 16% of 9127 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9292 | 9255 | -20% | -51% | 9133 | -31% | -61% | 8771 | -37% | -65% | 17% of 9263 | +104% |
| yes | 3553 | 3547 | -10% | -1% | 3512 | -21% | -6% | 3458 | -25% | -12% | 22% of 3550 | +25994% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9023 | 8983 | -17% | -48% | 8869 | -29% | -59% | 8527 | -35% | -63% | 18% of 8994 | +103% |
| yes | 3796 | 3793 | -16% | -3% | 3750 | -27% | -14% | 3676 | -31% | -23% | 19% of 3793 | +24352% |
