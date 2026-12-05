# Coin tracker

Updated 2026-12-05 01:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5024 (each once, at first sight)
- Scam filter: 3620 pass, 1404 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 833 | 822 | -6% | -9% | 798 | -33% | -36% | 637 | -46% | -63% | 34% of 826 | +70% |
| jup_trend | 2072 | 2063 | -11% | -1% | 1976 | -15% | -3% | 1859 | -17% | -5% | 10% of 2063 | +46148% |
| soltracker | 2249 | 2220 | -13% | -50% | 2120 | -22% | -59% | 1786 | -35% | -64% | 13% of 2223 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5024 | 4976 | -11% | -8% | 4766 | -20% | -34% | 4165 | -28% | -48% | 15% of 4983 | +19194% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1404 | 1396 | -5% | -2% | 1338 | -27% | -13% | 1205 | -29% | -24% | 17% of 1397 | +68180% |
| pass | 3620 | 3580 | -14% | -14% | 3428 | -17% | -39% | 2960 | -27% | -51% | 15% of 3586 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2840 | 2803 | -14% | -48% | 2681 | -25% | -59% | 2240 | -38% | -64% | 16% of 2807 | +114% |
| yes | 2184 | 2173 | -7% | -0% | 2085 | -13% | -2% | 1925 | -16% | -5% | 14% of 2176 | +43738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2938 | 2899 | -12% | -40% | 2776 | -23% | -56% | 2292 | -37% | -63% | 19% of 2906 | +111% |
| yes | 2072 | 2063 | -11% | -1% | 1976 | -15% | -3% | 1859 | -17% | -5% | 10% of 2063 | +46148% |
