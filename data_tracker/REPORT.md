# Coin tracker

Updated 2026-12-05 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5117 (each once, at first sight)
- Scam filter: 3693 pass, 1424 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 845 | 841 | -6% | -7% | 814 | -33% | -35% | 661 | -45% | -60% | 34% of 845 | +69% |
| jup_trend | 2091 | 2088 | -10% | -1% | 2015 | -15% | -3% | 1896 | -17% | -5% | 11% of 2088 | +45256% |
| soltracker | 2312 | 2295 | -13% | -50% | 2186 | -23% | -59% | 1854 | -36% | -64% | 13% of 2298 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5117 | 5093 | -11% | -8% | 4886 | -20% | -35% | 4291 | -28% | -48% | 15% of 5100 | +18720% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1424 | 1420 | -5% | -2% | 1361 | -27% | -15% | 1231 | -29% | -26% | 17% of 1421 | +66979% |
| pass | 3693 | 3673 | -14% | -14% | 3525 | -18% | -41% | 3060 | -28% | -51% | 15% of 3679 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2915 | 2894 | -14% | -48% | 2763 | -26% | -59% | 2325 | -39% | -64% | 16% of 2898 | +112% |
| yes | 2202 | 2199 | -7% | -0% | 2123 | -13% | -3% | 1966 | -16% | -5% | 15% of 2202 | +42956% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3012 | 2991 | -12% | -40% | 2857 | -24% | -56% | 2381 | -37% | -62% | 19% of 2998 | +110% |
| yes | 2091 | 2088 | -10% | -1% | 2015 | -15% | -3% | 1896 | -17% | -5% | 11% of 2088 | +45256% |
