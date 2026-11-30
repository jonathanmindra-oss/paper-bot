# Coin tracker

Updated 2026-11-30 10:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 793 (each once, at first sight)
- Scam filter: 511 pass, 282 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 53 | 48 | -21% | -16% | 16 | -29% | -20% | 0 | - | - | 22% of 50 | +42% |
| jup_trend | 564 | 523 | -0% | -0% | 207 | -3% | -1% | 0 | - | - | 0% of 523 | +7% |
| soltracker | 185 | 163 | -3% | -30% | 67 | +7% | -22% | 0 | - | - | 12% of 163 | +89% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 793 | 725 | -2% | -0% | 286 | -2% | -1% | 0 | - | - | 4% of 727 | +28% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 282 | 258 | +4% | -0% | 122 | +10% | -0% | 0 | - | - | 7% of 258 | +41% |
| pass | 511 | 467 | -5% | -1% | 164 | -10% | -2% | 0 | - | - | 3% of 469 | +18% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 218 | 192 | -9% | -35% | 76 | -1% | -27% | 0 | - | - | 13% of 193 | +88% |
| yes | 575 | 533 | +1% | -0% | 210 | -2% | -1% | 0 | - | - | 1% of 534 | +6% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 229 | 202 | -7% | -25% | 79 | +3% | -22% | 0 | - | - | 14% of 204 | +82% |
| yes | 564 | 523 | -0% | -0% | 207 | -3% | -1% | 0 | - | - | 0% of 523 | +7% |
