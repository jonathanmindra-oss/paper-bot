# Coin tracker

Updated 2026-12-02 06:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2570 (each once, at first sight)
- Scam filter: 1786 pass, 784 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 312 | 307 | -21% | -27% | 274 | -41% | -53% | 151 | -50% | -68% | 29% of 309 | +61% |
| jup_trend | 1404 | 1397 | -7% | -0% | 1324 | -9% | -2% | 1034 | -9% | -0% | 6% of 1397 | +68851% |
| soltracker | 928 | 922 | -14% | -46% | 845 | -35% | -58% | 568 | -41% | -62% | 12% of 922 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2570 | 2553 | -10% | -3% | 2377 | -20% | -11% | 1716 | -22% | -12% | 11% of 2555 | +38385% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 784 | 781 | -2% | -0% | 732 | -16% | -2% | 567 | -17% | -2% | 13% of 781 | +124546% |
| pass | 1786 | 1772 | -14% | -6% | 1645 | -23% | -19% | 1149 | -25% | -24% | 9% of 1774 | +45% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1158 | 1149 | -18% | -48% | 1053 | -37% | -60% | 684 | -45% | -64% | 14% of 1150 | +80% |
| yes | 1412 | 1404 | -4% | -0% | 1324 | -7% | -1% | 1032 | -7% | -0% | 7% of 1405 | +68851% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1166 | 1156 | -14% | -43% | 1053 | -35% | -57% | 682 | -42% | -62% | 16% of 1158 | +79% |
| yes | 1404 | 1397 | -7% | -0% | 1324 | -9% | -2% | 1034 | -9% | -0% | 6% of 1397 | +68851% |
