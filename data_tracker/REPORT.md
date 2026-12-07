# Coin tracker

Updated 2026-12-07 01:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6312 (each once, at first sight)
- Scam filter: 4564 pass, 1748 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1135 | 1128 | -9% | -10% | 1107 | -34% | -36% | 964 | -39% | -48% | 35% of 1132 | +69% |
| jup_trend | 2368 | 2355 | -10% | -1% | 2312 | -15% | -3% | 2231 | -20% | -6% | 12% of 2355 | +39452% |
| soltracker | 2972 | 2946 | -15% | -49% | 2858 | -27% | -60% | 2615 | -39% | -64% | 15% of 2949 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6312 | 6266 | -12% | -13% | 6118 | -23% | -40% | 5668 | -31% | -51% | 17% of 6273 | +14968% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1748 | 1737 | -5% | -2% | 1703 | -30% | -24% | 1561 | -31% | -35% | 20% of 1738 | +53555% |
| pass | 4564 | 4529 | -15% | -20% | 4415 | -20% | -44% | 4107 | -31% | -53% | 16% of 4535 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3796 | 3766 | -16% | -47% | 3653 | -28% | -59% | 3304 | -40% | -64% | 17% of 3770 | +107% |
| yes | 2516 | 2500 | -7% | -0% | 2465 | -15% | -3% | 2364 | -18% | -6% | 17% of 2503 | +37004% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3930 | 3897 | -14% | -40% | 3792 | -28% | -56% | 3423 | -38% | -61% | 20% of 3904 | +104% |
| yes | 2368 | 2355 | -10% | -1% | 2312 | -15% | -3% | 2231 | -20% | -6% | 12% of 2355 | +39452% |
