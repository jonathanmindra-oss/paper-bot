# Coin tracker

Updated 2026-12-02 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2641 (each once, at first sight)
- Scam filter: 1839 pass, 802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 320 | 316 | -21% | -27% | 292 | -43% | -56% | 172 | -51% | -68% | 31% of 318 | +61% |
| jup_trend | 1424 | 1418 | -6% | -0% | 1364 | -9% | -2% | 1076 | -8% | -0% | 6% of 1418 | +66833% |
| soltracker | 972 | 956 | -13% | -46% | 900 | -33% | -58% | 602 | -36% | -62% | 12% of 956 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2641 | 2616 | -10% | -3% | 2484 | -20% | -11% | 1813 | -21% | -12% | 11% of 2618 | +36735% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 802 | 797 | -2% | -0% | 758 | -17% | -2% | 599 | -17% | -2% | 13% of 797 | +120277% |
| pass | 1839 | 1819 | -13% | -6% | 1726 | -22% | -19% | 1214 | -22% | -24% | 10% of 1821 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1207 | 1188 | -17% | -48% | 1120 | -36% | -60% | 733 | -41% | -64% | 15% of 1189 | +81% |
| yes | 1434 | 1428 | -4% | -0% | 1364 | -7% | -1% | 1080 | -7% | -0% | 8% of 1429 | +66832% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1217 | 1198 | -14% | -43% | 1120 | -34% | -57% | 737 | -39% | -63% | 16% of 1200 | +81% |
| yes | 1424 | 1418 | -6% | -0% | 1364 | -9% | -2% | 1076 | -8% | -0% | 6% of 1418 | +66833% |
