# Coin tracker

Updated 2026-12-05 00:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4998 (each once, at first sight)
- Scam filter: 3599 pass, 1399 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 828 | 817 | -6% | -9% | 796 | -33% | -36% | 635 | -46% | -63% | 34% of 821 | +70% |
| jup_trend | 2065 | 2045 | -10% | -1% | 1969 | -15% | -3% | 1855 | -17% | -5% | 10% of 2045 | +46312% |
| soltracker | 2234 | 2211 | -13% | -50% | 2095 | -21% | -59% | 1777 | -39% | -64% | 13% of 2214 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4998 | 4944 | -11% | -8% | 4732 | -19% | -33% | 4150 | -29% | -48% | 15% of 4951 | +19335% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1399 | 1385 | -5% | -2% | 1329 | -27% | -13% | 1201 | -29% | -23% | 17% of 1386 | +68641% |
| pass | 3599 | 3559 | -14% | -14% | 3403 | -16% | -38% | 2949 | -29% | -51% | 15% of 3565 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2821 | 2789 | -14% | -48% | 2653 | -25% | -59% | 2231 | -41% | -64% | 16% of 2793 | +114% |
| yes | 2177 | 2155 | -7% | -0% | 2079 | -13% | -2% | 1919 | -16% | -4% | 14% of 2158 | +43864% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2919 | 2885 | -12% | -40% | 2749 | -23% | -56% | 2281 | -40% | -63% | 19% of 2892 | +111% |
| yes | 2065 | 2045 | -10% | -1% | 1969 | -15% | -3% | 1855 | -17% | -5% | 10% of 2045 | +46312% |
