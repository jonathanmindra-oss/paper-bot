# Coin tracker

Updated 2026-12-05 00:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4984 (each once, at first sight)
- Scam filter: 3587 pass, 1397 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 827 | 815 | -6% | -9% | 794 | -33% | -36% | 633 | -46% | -63% | 34% of 819 | +70% |
| jup_trend | 2063 | 2028 | -10% | -1% | 1968 | -15% | -3% | 1853 | -17% | -5% | 10% of 2028 | +46336% |
| soltracker | 2223 | 2198 | -13% | -50% | 2095 | -21% | -59% | 1763 | -39% | -64% | 13% of 2201 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4984 | 4912 | -11% | -8% | 4729 | -19% | -33% | 4132 | -29% | -47% | 15% of 4919 | +19348% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1397 | 1372 | -5% | -2% | 1328 | -27% | -12% | 1197 | -29% | -23% | 17% of 1373 | +68693% |
| pass | 3587 | 3540 | -13% | -13% | 3401 | -16% | -38% | 2935 | -29% | -51% | 14% of 3546 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2807 | 2775 | -14% | -48% | 2652 | -25% | -59% | 2218 | -41% | -64% | 16% of 2779 | +114% |
| yes | 2177 | 2137 | -7% | -0% | 2077 | -12% | -2% | 1914 | -15% | -4% | 14% of 2140 | +43906% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2907 | 2870 | -11% | -40% | 2747 | -23% | -56% | 2265 | -39% | -62% | 19% of 2877 | +111% |
| yes | 2063 | 2028 | -10% | -1% | 1968 | -15% | -3% | 1853 | -17% | -5% | 10% of 2028 | +46336% |
