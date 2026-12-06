# Coin tracker

Updated 2026-12-06 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6107 (each once, at first sight)
- Scam filter: 4409 pass, 1698 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1109 | 1096 | -9% | -9% | 1052 | -33% | -34% | 915 | -39% | -47% | 35% of 1100 | +67% |
| jup_trend | 2306 | 2297 | -10% | -1% | 2269 | -14% | -3% | 2184 | -20% | -6% | 11% of 2297 | +40199% |
| soltracker | 2850 | 2830 | -15% | -49% | 2763 | -27% | -60% | 2511 | -38% | -64% | 15% of 2833 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6107 | 6066 | -12% | -11% | 5934 | -22% | -39% | 5473 | -30% | -51% | 17% of 6073 | +15430% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1698 | 1686 | -5% | -2% | 1646 | -30% | -22% | 1515 | -30% | -33% | 19% of 1687 | +55405% |
| pass | 4409 | 4380 | -15% | -19% | 4288 | -19% | -43% | 3958 | -30% | -52% | 16% of 4386 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3641 | 3614 | -16% | -47% | 3514 | -28% | -59% | 3164 | -39% | -64% | 17% of 3618 | +108% |
| yes | 2466 | 2452 | -7% | -0% | 2420 | -14% | -3% | 2309 | -18% | -6% | 16% of 2455 | +37691% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3787 | 3755 | -14% | -40% | 3651 | -27% | -56% | 3275 | -37% | -61% | 20% of 3762 | +104% |
| yes | 2306 | 2297 | -10% | -1% | 2269 | -14% | -3% | 2184 | -20% | -6% | 11% of 2297 | +40199% |
