# Coin tracker

Updated 2026-12-06 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6217 (each once, at first sight)
- Scam filter: 4488 pass, 1729 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1125 | 1117 | -9% | -10% | 1088 | -34% | -36% | 945 | -39% | -47% | 35% of 1121 | +69% |
| jup_trend | 2341 | 2331 | -10% | -1% | 2291 | -15% | -3% | 2212 | -20% | -6% | 12% of 2331 | +39813% |
| soltracker | 2914 | 2895 | -15% | -49% | 2815 | -27% | -60% | 2576 | -38% | -64% | 15% of 2898 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6217 | 6180 | -13% | -12% | 6040 | -22% | -40% | 5593 | -30% | -51% | 17% of 6187 | +15161% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1729 | 1724 | -6% | -2% | 1681 | -30% | -23% | 1541 | -30% | -33% | 19% of 1725 | +54255% |
| pass | 4488 | 4456 | -15% | -19% | 4359 | -20% | -44% | 4052 | -30% | -53% | 16% of 4462 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3724 | 3697 | -16% | -47% | 3593 | -28% | -59% | 3251 | -39% | -64% | 17% of 3701 | +108% |
| yes | 2493 | 2483 | -7% | -0% | 2447 | -14% | -3% | 2342 | -18% | -6% | 17% of 2486 | +37276% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3862 | 3835 | -14% | -40% | 3735 | -27% | -56% | 3367 | -37% | -61% | 20% of 3842 | +104% |
| yes | 2341 | 2331 | -10% | -1% | 2291 | -15% | -3% | 2212 | -20% | -6% | 12% of 2331 | +39813% |
