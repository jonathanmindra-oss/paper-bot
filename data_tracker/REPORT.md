# Coin tracker

Updated 2026-12-07 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6538 (each once, at first sight)
- Scam filter: 4750 pass, 1788 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1201 | 1183 | -9% | -7% | 1140 | -34% | -34% | 1023 | -40% | -49% | 36% of 1187 | +67% |
| jup_trend | 2405 | 2401 | -11% | -1% | 2377 | -16% | -3% | 2262 | -20% | -7% | 12% of 2401 | +38375% |
| soltracker | 3097 | 3078 | -15% | -49% | 3004 | -28% | -59% | 2725 | -39% | -64% | 15% of 3081 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6538 | 6498 | -12% | -13% | 6358 | -23% | -41% | 5861 | -31% | -52% | 17% of 6505 | +14406% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1788 | 1780 | -5% | -2% | 1758 | -31% | -25% | 1621 | -31% | -38% | 20% of 1781 | +51884% |
| pass | 4750 | 4718 | -15% | -20% | 4600 | -21% | -45% | 4240 | -31% | -53% | 17% of 4724 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3968 | 3934 | -16% | -47% | 3832 | -29% | -59% | 3452 | -40% | -64% | 17% of 3938 | +106% |
| yes | 2570 | 2564 | -7% | -0% | 2526 | -15% | -3% | 2409 | -19% | -6% | 18% of 2567 | +36112% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4119 | 4083 | -13% | -39% | 3967 | -28% | -56% | 3585 | -38% | -61% | 21% of 4090 | +102% |
| yes | 2405 | 2401 | -11% | -1% | 2377 | -16% | -3% | 2262 | -20% | -7% | 12% of 2401 | +38375% |
