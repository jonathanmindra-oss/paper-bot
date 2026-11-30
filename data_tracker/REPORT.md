# Coin tracker

Updated 2026-11-30 22:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1447 (each once, at first sight)
- Scam filter: 957 pass, 490 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 129 | 118 | -26% | -24% | 91 | -45% | -51% | 0 | - | - | 28% of 120 | +48% |
| jup_trend | 910 | 896 | -2% | -0% | 767 | -3% | -1% | 0 | - | - | 2% of 896 | +118822% |
| soltracker | 442 | 420 | -18% | -44% | 292 | -31% | -58% | 0 | - | - | 10% of 420 | +80% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1447 | 1406 | -9% | -1% | 1137 | -13% | -3% | 0 | - | - | 7% of 1408 | +80179% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 490 | 482 | -1% | -0% | 400 | -10% | -1% | 0 | - | - | 9% of 482 | +227859% |
| pass | 957 | 924 | -13% | -2% | 737 | -15% | -4% | 0 | - | - | 6% of 926 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 528 | 500 | -22% | -45% | 351 | -33% | -59% | 0 | - | - | 12% of 501 | +76% |
| yes | 919 | 906 | -2% | -0% | 786 | -4% | -1% | 0 | - | - | 4% of 907 | +115950% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 537 | 510 | -20% | -42% | 370 | -34% | -58% | 0 | - | - | 14% of 512 | +73% |
| yes | 910 | 896 | -2% | -0% | 767 | -3% | -1% | 0 | - | - | 2% of 896 | +118822% |
