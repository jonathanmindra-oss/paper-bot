# Coin tracker

Updated 2026-12-08 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7270 (each once, at first sight)
- Scam filter: 5325 pass, 1945 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2608 | 2604 | -12% | -1% | 2567 | -18% | -4% | 2467 | -21% | -9% | 14% of 2604 | +35539% |
| soltracker | 3595 | 3573 | -16% | -48% | 3472 | -29% | -59% | 3200 | -39% | -64% | 15% of 3576 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7270 | 7240 | -13% | -16% | 7103 | -25% | -44% | 6737 | -31% | -53% | 18% of 7247 | +12902% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1945 | 1941 | -6% | -3% | 1905 | -32% | -29% | 1832 | -32% | -47% | 21% of 1942 | +47890% |
| pass | 5325 | 5299 | -16% | -23% | 5198 | -22% | -46% | 4905 | -31% | -54% | 17% of 5305 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4553 | 4530 | -17% | -46% | 4419 | -30% | -58% | 4111 | -39% | -64% | 17% of 4534 | +100% |
| yes | 2717 | 2710 | -8% | -0% | 2684 | -16% | -3% | 2626 | -20% | -7% | 19% of 2713 | +33990% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4648 | 4622 | -14% | -38% | 4522 | -29% | -55% | 4256 | -38% | -61% | 20% of 4629 | +98% |
| yes | 2608 | 2604 | -12% | -1% | 2567 | -18% | -4% | 2467 | -21% | -9% | 14% of 2604 | +35539% |
