# Coin tracker

Updated 2026-12-18 00:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12812 (each once, at first sight)
- Scam filter: 9126 pass, 3686 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3792 | 3783 | -16% | -3% | 3739 | -27% | -13% | 3666 | -30% | -23% | 19% of 3783 | +24423% |
| soltracker | 8017 | 7978 | -19% | -51% | 7871 | -30% | -61% | 7517 | -36% | -65% | 16% of 7985 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12812 | 12761 | -17% | -37% | 12611 | -28% | -56% | 12189 | -34% | -61% | 18% of 12772 | +7312% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3686 | 3673 | -11% | -27% | 3636 | -38% | -60% | 3488 | -41% | -65% | 23% of 3677 | +25144% |
| pass | 9126 | 9088 | -19% | -39% | 8975 | -24% | -55% | 8701 | -31% | -60% | 16% of 9095 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9263 | 9223 | -20% | -51% | 9107 | -31% | -61% | 8740 | -37% | -65% | 17% of 9231 | +104% |
| yes | 3549 | 3538 | -10% | -1% | 3504 | -21% | -6% | 3449 | -25% | -12% | 22% of 3541 | +26054% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8994 | 8952 | -17% | -48% | 8846 | -29% | -59% | 8497 | -35% | -63% | 18% of 8963 | +104% |
| yes | 3792 | 3783 | -16% | -3% | 3739 | -27% | -13% | 3666 | -30% | -23% | 19% of 3783 | +24423% |
