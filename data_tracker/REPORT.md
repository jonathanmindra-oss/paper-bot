# Coin tracker

Updated 2026-11-30 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1186 (each once, at first sight)
- Scam filter: 776 pass, 410 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 95 | 91 | -26% | -20% | 56 | -39% | -30% | 0 | - | - | 29% of 93 | +49% |
| jup_trend | 780 | 761 | -1% | -0% | 573 | -4% | -1% | 0 | - | - | 1% of 761 | +159044% |
| soltracker | 326 | 292 | -11% | -43% | 198 | -24% | -58% | 0 | - | - | 11% of 292 | +88% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1186 | 1131 | -5% | -1% | 818 | -11% | -2% | 0 | - | - | 6% of 1133 | +111433% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 410 | 398 | +2% | -0% | 296 | -8% | -1% | 0 | - | - | 9% of 398 | +307904% |
| pass | 776 | 733 | -9% | -1% | 522 | -12% | -3% | 0 | - | - | 4% of 735 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 386 | 350 | -16% | -45% | 231 | -27% | -58% | 0 | - | - | 12% of 351 | +82% |
| yes | 800 | 781 | -0% | -0% | 587 | -4% | -1% | 0 | - | - | 3% of 782 | +155252% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 406 | 370 | -14% | -39% | 245 | -27% | -55% | 0 | - | - | 16% of 372 | +81% |
| yes | 780 | 761 | -1% | -0% | 573 | -4% | -1% | 0 | - | - | 1% of 761 | +159044% |
