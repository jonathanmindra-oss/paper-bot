# Coin tracker

Updated 2026-12-07 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6392 (each once, at first sight)
- Scam filter: 4626 pass, 1766 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1146 | 1140 | -9% | -9% | 1117 | -34% | -36% | 988 | -39% | -49% | 35% of 1144 | +68% |
| jup_trend | 2383 | 2377 | -11% | -1% | 2332 | -15% | -3% | 2241 | -20% | -6% | 12% of 2377 | +39114% |
| soltracker | 3026 | 3003 | -15% | -49% | 2896 | -27% | -60% | 2652 | -39% | -64% | 15% of 3006 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6392 | 6357 | -13% | -13% | 6182 | -23% | -41% | 5738 | -31% | -51% | 17% of 6364 | +14814% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1766 | 1758 | -5% | -2% | 1724 | -30% | -24% | 1587 | -31% | -36% | 20% of 1759 | +52905% |
| pass | 4626 | 4599 | -15% | -20% | 4458 | -20% | -45% | 4151 | -31% | -53% | 16% of 4605 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3858 | 3831 | -16% | -47% | 3698 | -28% | -59% | 3356 | -40% | -64% | 17% of 3835 | +107% |
| yes | 2534 | 2526 | -7% | -0% | 2484 | -15% | -3% | 2382 | -18% | -6% | 17% of 2529 | +36722% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3995 | 3966 | -14% | -40% | 3836 | -28% | -56% | 3483 | -38% | -61% | 20% of 3973 | +104% |
| yes | 2383 | 2377 | -11% | -1% | 2332 | -15% | -3% | 2241 | -20% | -6% | 12% of 2377 | +39114% |
