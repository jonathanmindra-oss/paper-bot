# Coin tracker

Updated 2026-12-18 00:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12826 (each once, at first sight)
- Scam filter: 9137 pass, 3689 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3795 | 3789 | -16% | -3% | 3743 | -27% | -13% | 3673 | -31% | -23% | 19% of 3789 | +24397% |
| soltracker | 8028 | 7997 | -19% | -51% | 7883 | -30% | -61% | 7531 | -36% | -65% | 16% of 8004 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12826 | 12786 | -17% | -37% | 12627 | -28% | -56% | 12210 | -34% | -61% | 18% of 12797 | +7303% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3689 | 3678 | -11% | -27% | 3641 | -38% | -60% | 3491 | -41% | -65% | 23% of 3682 | +25109% |
| pass | 9137 | 9108 | -19% | -39% | 8986 | -24% | -55% | 8719 | -31% | -60% | 16% of 9115 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9274 | 9242 | -20% | -51% | 9120 | -31% | -61% | 8756 | -37% | -65% | 17% of 9250 | +104% |
| yes | 3552 | 3544 | -10% | -1% | 3507 | -21% | -6% | 3454 | -25% | -12% | 22% of 3547 | +26031% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9005 | 8971 | -17% | -48% | 8858 | -29% | -59% | 8511 | -35% | -63% | 18% of 8982 | +104% |
| yes | 3795 | 3789 | -16% | -3% | 3743 | -27% | -13% | 3673 | -31% | -23% | 19% of 3789 | +24397% |
