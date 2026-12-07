# Coin tracker

Updated 2026-12-07 10:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6567 (each once, at first sight)
- Scam filter: 4777 pass, 1790 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1222 | 1201 | -9% | -7% | 1146 | -34% | -34% | 1029 | -40% | -49% | 36% of 1205 | +67% |
| jup_trend | 2409 | 2406 | -11% | -1% | 2387 | -16% | -3% | 2265 | -20% | -7% | 12% of 2406 | +38214% |
| soltracker | 3101 | 3094 | -15% | -49% | 3024 | -28% | -60% | 2737 | -39% | -64% | 15% of 3097 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6567 | 6536 | -12% | -13% | 6394 | -24% | -42% | 5882 | -31% | -52% | 17% of 6543 | +14325% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1790 | 1788 | -5% | -2% | 1766 | -31% | -25% | 1630 | -32% | -39% | 20% of 1789 | +51650% |
| pass | 4777 | 4748 | -15% | -20% | 4628 | -21% | -45% | 4252 | -31% | -53% | 17% of 4754 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3985 | 3966 | -16% | -47% | 3858 | -29% | -59% | 3467 | -40% | -64% | 17% of 3970 | +105% |
| yes | 2582 | 2570 | -7% | -0% | 2536 | -15% | -3% | 2415 | -19% | -6% | 18% of 2573 | +35969% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4144 | 4116 | -13% | -39% | 3993 | -28% | -56% | 3603 | -38% | -61% | 21% of 4123 | +102% |
| yes | 2409 | 2406 | -11% | -1% | 2387 | -16% | -3% | 2265 | -20% | -7% | 12% of 2406 | +38214% |
