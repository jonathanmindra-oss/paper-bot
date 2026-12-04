# Coin tracker

Updated 2026-12-04 23:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4968 (each once, at first sight)
- Scam filter: 3574 pass, 1394 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 823 | 814 | -6% | -9% | 791 | -33% | -36% | 629 | -46% | -63% | 34% of 818 | +70% |
| jup_trend | 2060 | 2015 | -11% | -1% | 1962 | -15% | -3% | 1846 | -17% | -5% | 10% of 2015 | +46477% |
| soltracker | 2214 | 2185 | -12% | -50% | 2088 | -21% | -59% | 1752 | -39% | -64% | 13% of 2188 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4968 | 4885 | -11% | -8% | 4713 | -19% | -33% | 4110 | -29% | -47% | 15% of 4892 | +19413% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1394 | 1361 | -5% | -2% | 1325 | -26% | -12% | 1191 | -28% | -22% | 17% of 1362 | +68848% |
| pass | 3574 | 3524 | -13% | -13% | 3388 | -16% | -38% | 2919 | -29% | -51% | 14% of 3530 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2795 | 2762 | -14% | -48% | 2642 | -25% | -59% | 2202 | -41% | -64% | 16% of 2766 | +114% |
| yes | 2173 | 2123 | -7% | -0% | 2071 | -12% | -2% | 1908 | -15% | -4% | 14% of 2126 | +44033% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2894 | 2856 | -11% | -40% | 2737 | -22% | -56% | 2250 | -39% | -63% | 19% of 2863 | +112% |
| yes | 2060 | 2015 | -11% | -1% | 1962 | -15% | -3% | 1846 | -17% | -5% | 10% of 2015 | +46477% |
