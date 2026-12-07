# Coin tracker

Updated 2026-12-07 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6548 (each once, at first sight)
- Scam filter: 4759 pass, 1789 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1207 | 1185 | -9% | -7% | 1140 | -34% | -34% | 1026 | -40% | -49% | 36% of 1189 | +67% |
| jup_trend | 2406 | 2402 | -11% | -1% | 2380 | -16% | -3% | 2264 | -20% | -7% | 12% of 2402 | +38326% |
| soltracker | 3100 | 3086 | -15% | -49% | 3004 | -28% | -59% | 2732 | -39% | -64% | 15% of 3089 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6548 | 6509 | -12% | -13% | 6361 | -24% | -42% | 5873 | -31% | -52% | 17% of 6516 | +14399% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1789 | 1782 | -5% | -2% | 1758 | -31% | -25% | 1628 | -32% | -39% | 20% of 1783 | +51884% |
| pass | 4759 | 4727 | -15% | -20% | 4603 | -21% | -45% | 4245 | -31% | -53% | 17% of 4733 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3974 | 3944 | -16% | -47% | 3834 | -29% | -59% | 3460 | -40% | -64% | 17% of 3948 | +105% |
| yes | 2574 | 2565 | -7% | -0% | 2527 | -15% | -3% | 2413 | -19% | -6% | 18% of 2568 | +36097% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4128 | 4093 | -13% | -39% | 3967 | -28% | -56% | 3595 | -38% | -61% | 21% of 4100 | +102% |
| yes | 2406 | 2402 | -11% | -1% | 2380 | -16% | -3% | 2264 | -20% | -7% | 12% of 2402 | +38326% |
