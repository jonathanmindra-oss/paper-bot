# Coin tracker

Updated 2026-12-06 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6187 (each once, at first sight)
- Scam filter: 4462 pass, 1725 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1121 | 1113 | -9% | -10% | 1076 | -34% | -35% | 936 | -38% | -47% | 35% of 1117 | +69% |
| jup_trend | 2331 | 2323 | -10% | -1% | 2285 | -15% | -3% | 2208 | -20% | -6% | 12% of 2323 | +39917% |
| soltracker | 2898 | 2877 | -15% | -49% | 2801 | -27% | -60% | 2557 | -38% | -64% | 15% of 2880 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6187 | 6152 | -12% | -12% | 6010 | -22% | -40% | 5562 | -30% | -51% | 17% of 6159 | +15236% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1725 | 1718 | -6% | -2% | 1671 | -30% | -23% | 1532 | -30% | -33% | 19% of 1719 | +54578% |
| pass | 4462 | 4434 | -15% | -19% | 4339 | -19% | -44% | 4030 | -30% | -53% | 16% of 4440 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3701 | 3677 | -16% | -47% | 3570 | -28% | -59% | 3228 | -39% | -64% | 17% of 3681 | +108% |
| yes | 2486 | 2475 | -7% | -0% | 2440 | -14% | -3% | 2334 | -18% | -6% | 17% of 2478 | +37383% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3842 | 3815 | -14% | -40% | 3711 | -27% | -56% | 3340 | -37% | -61% | 20% of 3822 | +104% |
| yes | 2331 | 2323 | -10% | -1% | 2285 | -15% | -3% | 2208 | -20% | -6% | 12% of 2323 | +39917% |
