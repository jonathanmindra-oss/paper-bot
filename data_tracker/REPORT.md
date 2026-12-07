# Coin tracker

Updated 2026-12-07 08:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6516 (each once, at first sight)
- Scam filter: 4733 pass, 1783 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1189 | 1181 | -9% | -7% | 1133 | -34% | -35% | 1022 | -40% | -49% | 36% of 1185 | +68% |
| jup_trend | 2402 | 2400 | -11% | -1% | 2374 | -16% | -3% | 2260 | -20% | -7% | 12% of 2400 | +38423% |
| soltracker | 3089 | 3073 | -15% | -49% | 2994 | -28% | -59% | 2717 | -39% | -64% | 15% of 3076 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6516 | 6490 | -12% | -13% | 6338 | -23% | -42% | 5850 | -31% | -52% | 17% of 6497 | +14451% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1783 | 1779 | -5% | -2% | 1755 | -31% | -24% | 1616 | -31% | -38% | 20% of 1780 | +51973% |
| pass | 4733 | 4711 | -15% | -20% | 4583 | -21% | -45% | 4234 | -31% | -53% | 17% of 4717 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3948 | 3929 | -16% | -47% | 3818 | -29% | -59% | 3443 | -40% | -64% | 17% of 3933 | +106% |
| yes | 2568 | 2561 | -7% | -0% | 2520 | -15% | -3% | 2407 | -19% | -6% | 18% of 2564 | +36198% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4100 | 4076 | -13% | -39% | 3950 | -28% | -56% | 3576 | -38% | -61% | 21% of 4083 | +103% |
| yes | 2402 | 2400 | -11% | -1% | 2374 | -16% | -3% | 2260 | -20% | -7% | 12% of 2400 | +38423% |
