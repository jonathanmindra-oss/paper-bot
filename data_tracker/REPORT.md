# Coin tracker

Updated 2026-12-05 00:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5000 (each once, at first sight)
- Scam filter: 3600 pass, 1400 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 829 | 819 | -6% | -9% | 796 | -33% | -36% | 637 | -46% | -63% | 34% of 823 | +70% |
| jup_trend | 2066 | 2057 | -10% | -1% | 1973 | -15% | -3% | 1856 | -17% | -5% | 10% of 2057 | +46218% |
| soltracker | 2234 | 2211 | -13% | -50% | 2106 | -21% | -59% | 1777 | -39% | -64% | 13% of 2214 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5000 | 4958 | -11% | -8% | 4747 | -19% | -34% | 4153 | -29% | -48% | 15% of 4965 | +19271% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1400 | 1392 | -5% | -2% | 1335 | -27% | -13% | 1202 | -29% | -23% | 17% of 1393 | +68333% |
| pass | 3600 | 3566 | -13% | -13% | 3412 | -17% | -39% | 2951 | -29% | -51% | 15% of 3572 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2821 | 2791 | -14% | -48% | 2664 | -25% | -59% | 2231 | -41% | -64% | 16% of 2795 | +114% |
| yes | 2179 | 2167 | -7% | -0% | 2083 | -13% | -2% | 1922 | -16% | -4% | 14% of 2170 | +43780% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2920 | 2887 | -12% | -40% | 2760 | -23% | -56% | 2283 | -40% | -63% | 19% of 2894 | +111% |
| yes | 2066 | 2057 | -10% | -1% | 1973 | -15% | -3% | 1856 | -17% | -5% | 10% of 2057 | +46218% |
