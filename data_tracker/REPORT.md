# Coin tracker

Updated 2026-12-07 08:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6515 (each once, at first sight)
- Scam filter: 4732 pass, 1783 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1188 | 1176 | -9% | -7% | 1133 | -34% | -35% | 1020 | -40% | -49% | 36% of 1180 | +68% |
| jup_trend | 2402 | 2399 | -11% | -1% | 2372 | -16% | -3% | 2257 | -20% | -6% | 12% of 2399 | +38455% |
| soltracker | 3089 | 3073 | -15% | -49% | 2985 | -28% | -59% | 2708 | -39% | -64% | 15% of 3076 | +116% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6515 | 6484 | -12% | -13% | 6327 | -23% | -41% | 5838 | -31% | -51% | 17% of 6491 | +14476% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1783 | 1778 | -5% | -2% | 1753 | -30% | -24% | 1612 | -31% | -38% | 20% of 1779 | +52032% |
| pass | 4732 | 4706 | -15% | -20% | 4574 | -21% | -45% | 4226 | -31% | -53% | 16% of 4712 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3947 | 3925 | -16% | -47% | 3809 | -29% | -59% | 3434 | -40% | -64% | 17% of 3929 | +106% |
| yes | 2568 | 2559 | -7% | -0% | 2518 | -15% | -3% | 2404 | -19% | -6% | 18% of 2562 | +36226% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4099 | 4071 | -13% | -39% | 3941 | -28% | -56% | 3567 | -38% | -61% | 21% of 4078 | +103% |
| yes | 2402 | 2399 | -11% | -1% | 2372 | -16% | -3% | 2257 | -20% | -6% | 12% of 2399 | +38455% |
