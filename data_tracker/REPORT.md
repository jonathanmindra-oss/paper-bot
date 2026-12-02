# Coin tracker

Updated 2026-12-02 09:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2644 (each once, at first sight)
- Scam filter: 1841 pass, 803 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 320 | 316 | -21% | -27% | 292 | -43% | -56% | 175 | -51% | -68% | 31% of 318 | +61% |
| jup_trend | 1427 | 1418 | -6% | -0% | 1368 | -9% | -2% | 1077 | -8% | -0% | 6% of 1418 | +66637% |
| soltracker | 972 | 956 | -13% | -46% | 900 | -33% | -58% | 602 | -36% | -62% | 12% of 956 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2644 | 2616 | -10% | -3% | 2488 | -20% | -11% | 1817 | -21% | -12% | 11% of 2618 | +36676% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 803 | 797 | -2% | -0% | 758 | -17% | -2% | 602 | -17% | -3% | 13% of 797 | +120277% |
| pass | 1841 | 1819 | -13% | -6% | 1730 | -22% | -19% | 1215 | -22% | -24% | 10% of 1821 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1208 | 1188 | -17% | -48% | 1120 | -36% | -60% | 734 | -41% | -64% | 15% of 1189 | +81% |
| yes | 1436 | 1428 | -4% | -0% | 1368 | -7% | -1% | 1083 | -7% | -0% | 8% of 1429 | +66637% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1217 | 1198 | -14% | -43% | 1120 | -34% | -57% | 740 | -39% | -63% | 16% of 1200 | +81% |
| yes | 1427 | 1418 | -6% | -0% | 1368 | -9% | -2% | 1077 | -8% | -0% | 6% of 1418 | +66637% |
