# Coin tracker

Updated 2026-12-06 10:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5888 (each once, at first sight)
- Scam filter: 4257 pass, 1631 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1033 | 1025 | -8% | -8% | 999 | -33% | -31% | 864 | -39% | -47% | 35% of 1029 | +66% |
| jup_trend | 2265 | 2264 | -10% | -1% | 2244 | -16% | -3% | 2124 | -20% | -6% | 11% of 2264 | +40643% |
| soltracker | 2739 | 2724 | -15% | -50% | 2656 | -26% | -59% | 2364 | -38% | -64% | 14% of 2727 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5888 | 5864 | -12% | -11% | 5755 | -22% | -38% | 5221 | -30% | -51% | 16% of 5871 | +15905% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1631 | 1623 | -5% | -2% | 1593 | -28% | -19% | 1441 | -30% | -33% | 18% of 1624 | +57240% |
| pass | 4257 | 4241 | -15% | -18% | 4162 | -20% | -42% | 3780 | -30% | -52% | 16% of 4247 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3470 | 3452 | -16% | -47% | 3366 | -28% | -59% | 2981 | -40% | -64% | 17% of 3456 | +106% |
| yes | 2418 | 2412 | -7% | -0% | 2389 | -14% | -3% | 2240 | -18% | -6% | 16% of 2415 | +38178% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3609 | 3586 | -14% | -40% | 3497 | -26% | -56% | 3083 | -37% | -61% | 20% of 3593 | +104% |
| yes | 2265 | 2264 | -10% | -1% | 2244 | -16% | -3% | 2124 | -20% | -6% | 11% of 2264 | +40643% |
