# Coin tracker

Updated 2026-12-02 02:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2469 (each once, at first sight)
- Scam filter: 1716 pass, 753 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 290 | 283 | -21% | -26% | 254 | -41% | -51% | 138 | -51% | -68% | 29% of 285 | +61% |
| jup_trend | 1359 | 1348 | -7% | -0% | 1244 | -12% | -1% | 988 | -8% | -0% | 6% of 1348 | +73269% |
| soltracker | 892 | 873 | -16% | -46% | 783 | -34% | -58% | 530 | -40% | -61% | 12% of 873 | +72% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2469 | 2435 | -11% | -2% | 2221 | -22% | -9% | 1621 | -21% | -11% | 10% of 2437 | +41070% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 753 | 744 | -1% | -0% | 701 | -15% | -2% | 539 | -16% | -2% | 13% of 744 | +130040% |
| pass | 1716 | 1691 | -15% | -6% | 1520 | -25% | -16% | 1082 | -24% | -20% | 9% of 1693 | +38% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1110 | 1087 | -19% | -48% | 976 | -37% | -60% | 630 | -43% | -63% | 14% of 1088 | +72% |
| yes | 1359 | 1348 | -5% | -0% | 1245 | -10% | -1% | 991 | -7% | -0% | 7% of 1349 | +73209% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1110 | 1087 | -16% | -43% | 977 | -34% | -57% | 633 | -42% | -62% | 16% of 1089 | +71% |
| yes | 1359 | 1348 | -7% | -0% | 1244 | -12% | -1% | 988 | -8% | -0% | 6% of 1348 | +73269% |
