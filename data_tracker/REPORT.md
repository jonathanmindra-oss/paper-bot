# Coin tracker

Updated 2026-12-01 10:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1848 (each once, at first sight)
- Scam filter: 1239 pass, 609 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 183 | 175 | -25% | -28% | 145 | -47% | -63% | 51 | -49% | -66% | 28% of 177 | +55% |
| jup_trend | 1083 | 1077 | -4% | -0% | 1004 | -8% | -1% | 564 | -4% | +0% | 4% of 1077 | +90779% |
| soltracker | 622 | 602 | -21% | -45% | 551 | -34% | -59% | 185 | -27% | -61% | 12% of 602 | +68% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1848 | 1817 | -11% | -1% | 1664 | -19% | -6% | 791 | -12% | -3% | 9% of 1819 | +54799% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 609 | 602 | -4% | -0% | 554 | -13% | -1% | 282 | -7% | -0% | 11% of 602 | +164531% |
| pass | 1239 | 1215 | -15% | -3% | 1110 | -22% | -10% | 509 | -15% | -8% | 8% of 1217 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 759 | 734 | -24% | -49% | 660 | -37% | -60% | 217 | -31% | -63% | 14% of 735 | +66% |
| yes | 1089 | 1083 | -2% | -0% | 1004 | -7% | -1% | 574 | -5% | +0% | 5% of 1084 | +90779% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 765 | 740 | -21% | -44% | 660 | -36% | -59% | 227 | -31% | -62% | 16% of 742 | +66% |
| yes | 1083 | 1077 | -4% | -0% | 1004 | -8% | -1% | 564 | -4% | +0% | 4% of 1077 | +90779% |
