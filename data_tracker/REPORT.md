# Coin tracker

Updated 2026-11-30 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1329 (each once, at first sight)
- Scam filter: 871 pass, 458 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 110 | 102 | -27% | -20% | 79 | -43% | -50% | 0 | - | - | 30% of 104 | +52% |
| jup_trend | 859 | 819 | -2% | -0% | 674 | -4% | -1% | 0 | - | - | 2% of 819 | +135213% |
| soltracker | 382 | 356 | -17% | -48% | 248 | -28% | -58% | 0 | - | - | 11% of 356 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1329 | 1259 | -8% | -1% | 989 | -13% | -3% | 0 | - | - | 6% of 1261 | +92172% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 458 | 438 | +1% | -0% | 354 | -10% | -1% | 0 | - | - | 9% of 438 | +257465% |
| pass | 871 | 821 | -12% | -2% | 635 | -15% | -4% | 0 | - | - | 5% of 823 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 453 | 423 | -21% | -49% | 299 | -32% | -59% | 0 | - | - | 12% of 424 | +78% |
| yes | 876 | 836 | -1% | -0% | 690 | -5% | -1% | 0 | - | - | 4% of 837 | +132079% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 470 | 440 | -18% | -43% | 315 | -32% | -58% | 0 | - | - | 15% of 442 | +79% |
| yes | 859 | 819 | -2% | -0% | 674 | -4% | -1% | 0 | - | - | 2% of 819 | +135213% |
