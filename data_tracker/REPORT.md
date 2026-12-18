# Coin tracker

Updated 2026-12-18 02:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12864 (each once, at first sight)
- Scam filter: 9163 pass, 3701 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3803 | 3796 | -16% | -3% | 3752 | -27% | -14% | 3680 | -31% | -24% | 19% of 3796 | +24339% |
| soltracker | 8058 | 8039 | -19% | -51% | 7907 | -30% | -61% | 7550 | -36% | -65% | 16% of 8046 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12864 | 12834 | -17% | -38% | 12660 | -29% | -56% | 12236 | -34% | -61% | 18% of 12845 | +7284% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3701 | 3692 | -12% | -28% | 3650 | -38% | -60% | 3501 | -41% | -65% | 23% of 3696 | +25047% |
| pass | 9163 | 9142 | -19% | -40% | 9010 | -25% | -55% | 8735 | -31% | -60% | 16% of 9149 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9307 | 9284 | -20% | -51% | 9147 | -31% | -61% | 8774 | -37% | -65% | 17% of 9292 | +104% |
| yes | 3557 | 3550 | -10% | -1% | 3513 | -21% | -6% | 3462 | -26% | -12% | 22% of 3553 | +25987% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9035 | 9012 | -17% | -48% | 8882 | -29% | -59% | 8530 | -35% | -63% | 18% of 9023 | +103% |
| yes | 3803 | 3796 | -16% | -3% | 3752 | -27% | -14% | 3680 | -31% | -24% | 19% of 3796 | +24339% |
