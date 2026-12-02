# Coin tracker

Updated 2026-12-02 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2579 (each once, at first sight)
- Scam filter: 1792 pass, 787 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 312 | 308 | -22% | -28% | 274 | -41% | -53% | 153 | -50% | -68% | 29% of 310 | +61% |
| jup_trend | 1405 | 1397 | -7% | -0% | 1325 | -9% | -2% | 1038 | -9% | -0% | 6% of 1397 | +68799% |
| soltracker | 936 | 922 | -14% | -46% | 845 | -35% | -58% | 568 | -41% | -62% | 12% of 922 | +83% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2579 | 2554 | -10% | -3% | 2378 | -20% | -11% | 1722 | -22% | -12% | 11% of 2556 | +38369% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 787 | 781 | -2% | -0% | 732 | -16% | -2% | 568 | -17% | -2% | 13% of 781 | +124546% |
| pass | 1792 | 1773 | -14% | -6% | 1646 | -23% | -19% | 1154 | -25% | -23% | 9% of 1775 | +45% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1166 | 1149 | -18% | -48% | 1053 | -37% | -60% | 686 | -45% | -64% | 14% of 1150 | +80% |
| yes | 1413 | 1405 | -5% | -0% | 1325 | -7% | -1% | 1036 | -7% | -0% | 7% of 1406 | +68799% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1174 | 1157 | -14% | -43% | 1053 | -35% | -57% | 684 | -42% | -62% | 16% of 1159 | +79% |
| yes | 1405 | 1397 | -7% | -0% | 1325 | -9% | -2% | 1038 | -9% | -0% | 6% of 1397 | +68799% |
