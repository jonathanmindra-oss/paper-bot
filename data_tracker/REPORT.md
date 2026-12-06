# Coin tracker

Updated 2026-12-06 06:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5813 (each once, at first sight)
- Scam filter: 4207 pass, 1606 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1016 | 1006 | -8% | -8% | 953 | -32% | -30% | 843 | -39% | -49% | 35% of 1010 | +64% |
| jup_trend | 2252 | 2248 | -10% | -1% | 2226 | -16% | -3% | 2104 | -20% | -7% | 11% of 2248 | +40971% |
| soltracker | 2692 | 2670 | -15% | -50% | 2597 | -25% | -59% | 2326 | -38% | -64% | 14% of 2673 | +119% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5813 | 5778 | -12% | -10% | 5635 | -22% | -37% | 5142 | -30% | -51% | 16% of 5785 | +16242% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1606 | 1598 | -5% | -2% | 1553 | -28% | -18% | 1426 | -30% | -33% | 18% of 1599 | +58711% |
| pass | 4207 | 4180 | -15% | -18% | 4082 | -19% | -42% | 3716 | -30% | -52% | 16% of 4186 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3415 | 3386 | -16% | -47% | 3278 | -27% | -59% | 2931 | -39% | -64% | 17% of 3390 | +107% |
| yes | 2398 | 2392 | -7% | -0% | 2357 | -14% | -3% | 2211 | -18% | -6% | 16% of 2395 | +38695% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3547 | 3516 | -14% | -40% | 3395 | -25% | -56% | 3024 | -37% | -61% | 20% of 3523 | +104% |
| yes | 2252 | 2248 | -10% | -1% | 2226 | -16% | -3% | 2104 | -20% | -7% | 11% of 2248 | +40971% |
