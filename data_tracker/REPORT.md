# Coin tracker

Updated 2026-12-07 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6271 (each once, at first sight)
- Scam filter: 4533 pass, 1738 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1132 | 1125 | -9% | -10% | 1098 | -34% | -36% | 949 | -39% | -47% | 35% of 1129 | +69% |
| jup_trend | 2353 | 2348 | -10% | -1% | 2302 | -15% | -3% | 2225 | -20% | -6% | 12% of 2348 | +39623% |
| soltracker | 2949 | 2928 | -15% | -49% | 2839 | -27% | -60% | 2597 | -39% | -64% | 15% of 2931 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6271 | 6238 | -12% | -12% | 6082 | -23% | -40% | 5630 | -30% | -51% | 17% of 6245 | +15056% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1738 | 1733 | -5% | -2% | 1689 | -30% | -23% | 1551 | -30% | -34% | 19% of 1734 | +53998% |
| pass | 4533 | 4505 | -15% | -19% | 4393 | -20% | -44% | 4079 | -30% | -53% | 16% of 4511 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3769 | 3743 | -16% | -47% | 3625 | -28% | -59% | 3274 | -39% | -64% | 17% of 3747 | +107% |
| yes | 2502 | 2495 | -7% | -0% | 2457 | -15% | -3% | 2356 | -18% | -6% | 17% of 2498 | +37124% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3904 | 3876 | -13% | -40% | 3766 | -27% | -56% | 3391 | -37% | -61% | 20% of 3883 | +104% |
| yes | 2353 | 2348 | -10% | -1% | 2302 | -15% | -3% | 2225 | -20% | -6% | 12% of 2348 | +39623% |
