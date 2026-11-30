# Coin tracker

Updated 2026-11-30 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1187 (each once, at first sight)
- Scam filter: 776 pass, 411 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 95 | 91 | -26% | -20% | 56 | -39% | -30% | 0 | - | - | 29% of 93 | +49% |
| jup_trend | 781 | 767 | -1% | -0% | 573 | -4% | -1% | 0 | - | - | 1% of 767 | +159044% |
| soltracker | 326 | 292 | -11% | -43% | 198 | -24% | -58% | 0 | - | - | 11% of 292 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1187 | 1137 | -5% | -1% | 818 | -11% | -2% | 0 | - | - | 6% of 1139 | +111433% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 411 | 400 | +2% | -0% | 296 | -8% | -1% | 0 | - | - | 9% of 400 | +307904% |
| pass | 776 | 737 | -9% | -1% | 522 | -12% | -3% | 0 | - | - | 4% of 739 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 386 | 351 | -16% | -44% | 231 | -27% | -58% | 0 | - | - | 12% of 352 | +82% |
| yes | 801 | 786 | -0% | -0% | 587 | -4% | -1% | 0 | - | - | 3% of 787 | +155252% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 406 | 370 | -14% | -39% | 245 | -27% | -55% | 0 | - | - | 16% of 372 | +81% |
| yes | 781 | 767 | -1% | -0% | 573 | -4% | -1% | 0 | - | - | 1% of 767 | +159044% |
