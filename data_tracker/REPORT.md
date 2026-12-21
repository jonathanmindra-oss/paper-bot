# Coin tracker

Updated 2026-12-21 19:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14980 (each once, at first sight)
- Scam filter: 10522 pass, 4458 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4173 | 4168 | -17% | -4% | 4142 | -28% | -19% | 4072 | -32% | -31% | 20% of 4168 | +22056% |
| soltracker | 9828 | 9792 | -18% | -51% | 9670 | -30% | -60% | 9331 | -33% | -64% | 16% of 9799 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14980 | 14935 | -17% | -39% | 14791 | -29% | -56% | 14387 | -32% | -61% | 18% of 14946 | +6250% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4458 | 4446 | -11% | -32% | 4394 | -37% | -60% | 4246 | -38% | -65% | 23% of 4450 | +20829% |
| pass | 10522 | 10489 | -19% | -41% | 10397 | -26% | -55% | 10141 | -30% | -60% | 16% of 10496 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11187 | 11148 | -19% | -51% | 11016 | -31% | -61% | 10660 | -34% | -65% | 17% of 11156 | +104% |
| yes | 3793 | 3787 | -10% | -1% | 3775 | -22% | -7% | 3727 | -27% | -14% | 23% of 3790 | +24189% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10781 | 10741 | -17% | -48% | 10623 | -30% | -59% | 10289 | -32% | -63% | 18% of 10752 | +104% |
| yes | 4173 | 4168 | -17% | -4% | 4142 | -28% | -19% | 4072 | -32% | -31% | 20% of 4168 | +22056% |
