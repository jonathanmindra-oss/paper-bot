# Coin tracker

Updated 2026-12-04 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4892 (each once, at first sight)
- Scam filter: 3530 pass, 1362 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 818 | 809 | -6% | -9% | 785 | -33% | -36% | 624 | -46% | -64% | 34% of 813 | +70% |
| jup_trend | 2015 | 1998 | -11% | -1% | 1954 | -14% | -3% | 1835 | -16% | -5% | 10% of 1998 | +46668% |
| soltracker | 2188 | 2165 | -12% | -50% | 2049 | -21% | -59% | 1724 | -39% | -64% | 13% of 2168 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4892 | 4843 | -11% | -8% | 4662 | -19% | -33% | 4067 | -29% | -47% | 15% of 4850 | +19625% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1362 | 1354 | -5% | -2% | 1318 | -26% | -12% | 1180 | -28% | -22% | 17% of 1355 | +69214% |
| pass | 3530 | 3489 | -13% | -13% | 3344 | -16% | -38% | 2887 | -29% | -51% | 14% of 3495 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2766 | 2736 | -13% | -48% | 2598 | -24% | -59% | 2170 | -41% | -64% | 16% of 2740 | +115% |
| yes | 2126 | 2107 | -8% | -0% | 2064 | -12% | -2% | 1897 | -15% | -4% | 14% of 2110 | +44182% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2863 | 2831 | -11% | -40% | 2694 | -22% | -56% | 2218 | -39% | -63% | 18% of 2838 | +113% |
| yes | 2015 | 1998 | -11% | -1% | 1954 | -14% | -3% | 1835 | -16% | -5% | 10% of 1998 | +46668% |
