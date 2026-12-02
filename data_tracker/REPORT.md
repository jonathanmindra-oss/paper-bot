# Coin tracker

Updated 2026-12-02 09:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2640 (each once, at first sight)
- Scam filter: 1838 pass, 802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 320 | 314 | -21% | -28% | 292 | -43% | -56% | 169 | -50% | -67% | 30% of 316 | +61% |
| jup_trend | 1423 | 1417 | -6% | -0% | 1361 | -10% | -2% | 1074 | -8% | -0% | 6% of 1417 | +66980% |
| soltracker | 972 | 956 | -13% | -46% | 900 | -33% | -58% | 601 | -36% | -62% | 12% of 956 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2640 | 2613 | -10% | -3% | 2481 | -21% | -11% | 1807 | -21% | -12% | 11% of 2615 | +36780% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 802 | 796 | -2% | -0% | 758 | -17% | -2% | 596 | -17% | -2% | 13% of 796 | +120277% |
| pass | 1838 | 1817 | -13% | -6% | 1723 | -22% | -20% | 1211 | -22% | -24% | 10% of 1819 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1207 | 1187 | -17% | -48% | 1120 | -36% | -60% | 732 | -41% | -64% | 15% of 1188 | +81% |
| yes | 1433 | 1426 | -4% | -0% | 1361 | -7% | -1% | 1075 | -7% | -0% | 7% of 1427 | +66979% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1217 | 1196 | -14% | -43% | 1120 | -34% | -57% | 733 | -38% | -63% | 16% of 1198 | +81% |
| yes | 1423 | 1417 | -6% | -0% | 1361 | -10% | -2% | 1074 | -8% | -0% | 6% of 1417 | +66980% |
