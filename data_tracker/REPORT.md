# Coin tracker

Updated 2026-12-04 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4815 (each once, at first sight)
- Scam filter: 3466 pass, 1349 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 810 | 798 | -6% | -9% | 740 | -32% | -36% | 606 | -47% | -66% | 34% of 802 | +71% |
| jup_trend | 1989 | 1976 | -10% | -1% | 1934 | -14% | -3% | 1814 | -17% | -4% | 10% of 1976 | +47150% |
| soltracker | 2145 | 2119 | -12% | -50% | 2003 | -20% | -59% | 1666 | -39% | -63% | 13% of 2121 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4815 | 4765 | -11% | -8% | 4555 | -18% | -32% | 3971 | -29% | -46% | 15% of 4771 | +20085% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1349 | 1338 | -5% | -2% | 1286 | -26% | -10% | 1161 | -28% | -22% | 17% of 1338 | +70934% |
| pass | 3466 | 3427 | -13% | -13% | 3269 | -16% | -38% | 2810 | -30% | -51% | 14% of 3433 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2716 | 2680 | -13% | -48% | 2522 | -24% | -59% | 2097 | -41% | -64% | 15% of 2683 | +117% |
| yes | 2099 | 2085 | -7% | -0% | 2033 | -12% | -2% | 1874 | -16% | -4% | 14% of 2088 | +44856% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2812 | 2775 | -11% | -40% | 2607 | -22% | -56% | 2143 | -40% | -63% | 18% of 2781 | +115% |
| yes | 1989 | 1976 | -10% | -1% | 1934 | -14% | -3% | 1814 | -17% | -4% | 10% of 1976 | +47150% |
