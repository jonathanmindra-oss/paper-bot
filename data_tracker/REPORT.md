# Coin tracker

Updated 2026-11-30 14:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1074 (each once, at first sight)
- Scam filter: 689 pass, 385 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 84 | 79 | -22% | -19% | 43 | -33% | -27% | 0 | - | - | 27% of 81 | +52% |
| jup_trend | 729 | 681 | -1% | -0% | 501 | -3% | -1% | 0 | - | - | 1% of 681 | +181900% |
| soltracker | 273 | 248 | -7% | -40% | 153 | -19% | -54% | 0 | - | - | 11% of 248 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1074 | 996 | -4% | -1% | 689 | -8% | -2% | 0 | - | - | 5% of 998 | +132289% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 385 | 358 | +3% | -0% | 246 | -4% | -1% | 0 | - | - | 9% of 358 | +370475% |
| pass | 689 | 638 | -8% | -1% | 443 | -11% | -3% | 0 | - | - | 4% of 640 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 326 | 299 | -13% | -40% | 179 | -24% | -55% | 0 | - | - | 12% of 300 | +83% |
| yes | 748 | 697 | -0% | -0% | 510 | -3% | -1% | 0 | - | - | 3% of 698 | +178691% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 345 | 315 | -10% | -36% | 188 | -23% | -50% | 0 | - | - | 15% of 317 | +81% |
| yes | 729 | 681 | -1% | -0% | 501 | -3% | -1% | 0 | - | - | 1% of 681 | +181900% |
