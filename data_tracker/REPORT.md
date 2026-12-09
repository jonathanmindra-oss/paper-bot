# Coin tracker

Updated 2026-12-09 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7439 (each once, at first sight)
- Scam filter: 5456 pass, 1983 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2654 | 2647 | -12% | -1% | 2607 | -19% | -5% | 2517 | -21% | -9% | 14% of 2647 | +34995% |
| soltracker | 3722 | 3690 | -17% | -48% | 3593 | -29% | -59% | 3314 | -39% | -64% | 15% of 3693 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7439 | 7396 | -14% | -17% | 7263 | -25% | -44% | 6898 | -32% | -53% | 18% of 7403 | +12620% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1983 | 1971 | -7% | -3% | 1944 | -32% | -30% | 1863 | -32% | -47% | 21% of 1972 | +46931% |
| pass | 5456 | 5425 | -16% | -23% | 5319 | -23% | -47% | 5035 | -32% | -54% | 17% of 5431 | +75% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4687 | 4652 | -17% | -47% | 4550 | -30% | -58% | 4242 | -39% | -63% | 17% of 4656 | +99% |
| yes | 2752 | 2744 | -8% | -0% | 2713 | -17% | -3% | 2656 | -20% | -7% | 19% of 2747 | +33627% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4771 | 4735 | -15% | -39% | 4642 | -29% | -55% | 4367 | -38% | -61% | 20% of 4742 | +97% |
| yes | 2654 | 2647 | -12% | -1% | 2607 | -19% | -5% | 2517 | -21% | -9% | 14% of 2647 | +34995% |
