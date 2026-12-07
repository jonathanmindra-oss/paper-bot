# Coin tracker

Updated 2026-12-07 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6544 (each once, at first sight)
- Scam filter: 4755 pass, 1789 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1206 | 1184 | -9% | -7% | 1140 | -34% | -34% | 1024 | -40% | -49% | 36% of 1188 | +67% |
| jup_trend | 2406 | 2402 | -11% | -1% | 2379 | -16% | -3% | 2264 | -20% | -7% | 12% of 2402 | +38342% |
| soltracker | 3097 | 3086 | -15% | -49% | 3004 | -28% | -59% | 2725 | -39% | -64% | 15% of 3089 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6544 | 6508 | -12% | -13% | 6360 | -24% | -41% | 5864 | -31% | -52% | 17% of 6515 | +14402% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1789 | 1782 | -5% | -2% | 1758 | -31% | -25% | 1622 | -32% | -38% | 20% of 1783 | +51884% |
| pass | 4755 | 4726 | -15% | -20% | 4602 | -21% | -45% | 4242 | -31% | -53% | 17% of 4732 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3970 | 3943 | -16% | -47% | 3834 | -29% | -59% | 3453 | -40% | -64% | 17% of 3947 | +105% |
| yes | 2574 | 2565 | -7% | -0% | 2526 | -15% | -3% | 2411 | -19% | -6% | 18% of 2568 | +36112% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4124 | 4092 | -13% | -39% | 3967 | -28% | -56% | 3586 | -38% | -61% | 21% of 4099 | +102% |
| yes | 2406 | 2402 | -11% | -1% | 2379 | -16% | -3% | 2264 | -20% | -7% | 12% of 2402 | +38342% |
