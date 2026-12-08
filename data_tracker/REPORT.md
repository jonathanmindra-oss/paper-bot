# Coin tracker

Updated 2026-12-08 15:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7189 (each once, at first sight)
- Scam filter: 5260 pass, 1929 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2582 | 2578 | -12% | -1% | 2561 | -18% | -4% | 2438 | -21% | -8% | 13% of 2578 | +35622% |
| soltracker | 3540 | 3510 | -16% | -48% | 3444 | -29% | -59% | 3130 | -40% | -64% | 15% of 3513 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7189 | 7151 | -13% | -15% | 7069 | -25% | -43% | 6639 | -32% | -52% | 18% of 7158 | +12964% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1929 | 1921 | -6% | -3% | 1901 | -32% | -29% | 1810 | -33% | -46% | 21% of 1922 | +47990% |
| pass | 5260 | 5230 | -16% | -22% | 5168 | -22% | -46% | 4829 | -31% | -53% | 17% of 5236 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4492 | 4459 | -17% | -46% | 4387 | -30% | -58% | 4037 | -39% | -64% | 17% of 4463 | +100% |
| yes | 2697 | 2692 | -7% | -0% | 2682 | -16% | -3% | 2602 | -20% | -7% | 19% of 2695 | +34015% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4593 | 4559 | -14% | -38% | 4494 | -28% | -55% | 4187 | -38% | -61% | 20% of 4566 | +98% |
| yes | 2582 | 2578 | -12% | -1% | 2561 | -18% | -4% | 2438 | -21% | -8% | 13% of 2578 | +35622% |
