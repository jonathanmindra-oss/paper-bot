# Coin tracker

Updated 2026-12-05 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4983 (each once, at first sight)
- Scam filter: 3586 pass, 1397 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 826 | 815 | -6% | -9% | 794 | -33% | -36% | 633 | -46% | -63% | 34% of 819 | +70% |
| jup_trend | 2063 | 2025 | -10% | -1% | 1965 | -15% | -3% | 1851 | -17% | -5% | 10% of 2025 | +46407% |
| soltracker | 2223 | 2198 | -13% | -50% | 2095 | -21% | -59% | 1763 | -39% | -64% | 13% of 2201 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4983 | 4909 | -11% | -8% | 4726 | -19% | -33% | 4130 | -29% | -47% | 15% of 4916 | +19360% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1397 | 1370 | -5% | -2% | 1328 | -27% | -12% | 1197 | -29% | -23% | 17% of 1371 | +68693% |
| pass | 3586 | 3539 | -13% | -14% | 3398 | -16% | -38% | 2933 | -29% | -51% | 14% of 3545 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2807 | 2775 | -14% | -48% | 2651 | -25% | -59% | 2217 | -41% | -64% | 16% of 2779 | +114% |
| yes | 2176 | 2134 | -7% | -0% | 2075 | -12% | -2% | 1913 | -15% | -4% | 14% of 2137 | +43948% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2906 | 2870 | -11% | -40% | 2747 | -23% | -56% | 2265 | -39% | -62% | 19% of 2877 | +111% |
| yes | 2063 | 2025 | -10% | -1% | 1965 | -15% | -3% | 1851 | -17% | -5% | 10% of 2025 | +46407% |
