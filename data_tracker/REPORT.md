# Coin tracker

Updated 2026-12-01 12:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1909 (each once, at first sight)
- Scam filter: 1280 pass, 629 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 198 | 190 | -25% | -34% | 156 | -46% | -58% | 72 | -52% | -68% | 29% of 192 | +55% |
| jup_trend | 1104 | 1090 | -4% | -0% | 1052 | -9% | -1% | 639 | -5% | +0% | 4% of 1090 | +86639% |
| soltracker | 648 | 633 | -20% | -45% | 576 | -34% | -59% | 223 | -31% | -62% | 12% of 633 | +75% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1909 | 1872 | -11% | -2% | 1747 | -19% | -6% | 922 | -14% | -5% | 9% of 1874 | +52200% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 629 | 616 | -4% | -0% | 575 | -14% | -1% | 333 | -10% | -1% | 12% of 616 | +158526% |
| pass | 1280 | 1256 | -15% | -4% | 1172 | -22% | -10% | 589 | -16% | -9% | 8% of 1258 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 800 | 776 | -24% | -49% | 698 | -37% | -60% | 270 | -35% | -63% | 14% of 777 | +74% |
| yes | 1109 | 1096 | -2% | -0% | 1049 | -7% | -1% | 652 | -6% | +0% | 6% of 1097 | +86885% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 805 | 782 | -21% | -44% | 695 | -35% | -58% | 283 | -36% | -63% | 16% of 784 | +72% |
| yes | 1104 | 1090 | -4% | -0% | 1052 | -9% | -1% | 639 | -5% | +0% | 4% of 1090 | +86639% |
