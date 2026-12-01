# Coin tracker

Updated 2026-12-01 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1940 (each once, at first sight)
- Scam filter: 1306 pass, 634 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 205 | 195 | -26% | -33% | 162 | -46% | -58% | 75 | -50% | -66% | 29% of 197 | +55% |
| jup_trend | 1125 | 1099 | -4% | -0% | 1062 | -8% | -1% | 655 | -5% | +0% | 4% of 1099 | +85823% |
| soltracker | 657 | 648 | -21% | -46% | 582 | -34% | -59% | 232 | -32% | -62% | 12% of 648 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1940 | 1901 | -12% | -2% | 1769 | -19% | -6% | 950 | -14% | -5% | 9% of 1903 | +51551% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 634 | 628 | -5% | -0% | 585 | -14% | -1% | 339 | -10% | -1% | 12% of 628 | +155816% |
| pass | 1306 | 1273 | -15% | -4% | 1184 | -22% | -11% | 611 | -17% | -9% | 8% of 1275 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 810 | 796 | -24% | -49% | 710 | -37% | -60% | 281 | -35% | -63% | 14% of 797 | +73% |
| yes | 1130 | 1105 | -2% | -0% | 1059 | -7% | -1% | 669 | -6% | +0% | 6% of 1106 | +86065% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 815 | 802 | -22% | -44% | 707 | -36% | -58% | 295 | -36% | -63% | 16% of 804 | +71% |
| yes | 1125 | 1099 | -4% | -0% | 1062 | -8% | -1% | 655 | -5% | +0% | 4% of 1099 | +85823% |
