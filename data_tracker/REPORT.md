# Coin tracker

Updated 2026-12-04 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4983 (each once, at first sight)
- Scam filter: 3586 pass, 1397 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 826 | 815 | -6% | -9% | 794 | -33% | -36% | 632 | -46% | -63% | 34% of 819 | +70% |
| jup_trend | 2063 | 2016 | -11% | -1% | 1965 | -15% | -3% | 1848 | -17% | -5% | 10% of 2016 | +46407% |
| soltracker | 2223 | 2198 | -13% | -50% | 2095 | -21% | -59% | 1763 | -39% | -64% | 13% of 2201 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4983 | 4900 | -11% | -8% | 4726 | -19% | -33% | 4126 | -29% | -47% | 15% of 4907 | +19360% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1397 | 1365 | -5% | -2% | 1328 | -27% | -12% | 1196 | -29% | -23% | 17% of 1366 | +68693% |
| pass | 3586 | 3535 | -13% | -14% | 3398 | -16% | -38% | 2930 | -29% | -51% | 14% of 3541 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2807 | 2775 | -14% | -48% | 2651 | -25% | -59% | 2215 | -41% | -64% | 16% of 2779 | +114% |
| yes | 2176 | 2125 | -7% | -0% | 2075 | -12% | -2% | 1911 | -15% | -4% | 14% of 2128 | +43948% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2906 | 2870 | -11% | -40% | 2747 | -23% | -56% | 2264 | -39% | -62% | 19% of 2877 | +111% |
| yes | 2063 | 2016 | -11% | -1% | 1965 | -15% | -3% | 1848 | -17% | -5% | 10% of 2016 | +46407% |
