# Coin tracker

Updated 2026-12-09 06:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7594 (each once, at first sight)
- Scam filter: 5563 pass, 2031 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2689 | 2684 | -12% | -1% | 2656 | -19% | -5% | 2553 | -22% | -9% | 14% of 2684 | +34351% |
| soltracker | 3844 | 3824 | -16% | -48% | 3732 | -30% | -59% | 3405 | -40% | -63% | 15% of 3827 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7594 | 7565 | -14% | -18% | 7447 | -26% | -45% | 7022 | -32% | -53% | 18% of 7572 | +12310% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2031 | 2024 | -6% | -3% | 1984 | -32% | -32% | 1889 | -32% | -49% | 21% of 2025 | +45987% |
| pass | 5563 | 5541 | -17% | -25% | 5463 | -23% | -47% | 5133 | -32% | -54% | 16% of 5547 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4819 | 4796 | -17% | -47% | 4696 | -31% | -59% | 4346 | -39% | -63% | 17% of 4800 | +99% |
| yes | 2775 | 2769 | -8% | -0% | 2751 | -17% | -3% | 2676 | -21% | -7% | 19% of 2772 | +33164% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4891 | 4867 | -15% | -40% | 4777 | -29% | -56% | 4455 | -38% | -61% | 20% of 4874 | +97% |
| yes | 2689 | 2684 | -12% | -1% | 2656 | -19% | -5% | 2553 | -22% | -9% | 14% of 2684 | +34351% |
