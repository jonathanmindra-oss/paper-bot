# Coin tracker

Updated 2026-12-01 00:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1541 (each once, at first sight)
- Scam filter: 1027 pass, 514 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 135 | 129 | -27% | -25% | 102 | -46% | -51% | 0 | - | - | 27% of 131 | +46% |
| jup_trend | 956 | 929 | -4% | -0% | 817 | -4% | -1% | 0 | - | - | 3% of 929 | +111551% |
| soltracker | 485 | 466 | -20% | -44% | 356 | -35% | -59% | 0 | - | - | 11% of 466 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1541 | 1489 | -10% | -1% | 1257 | -16% | -3% | 0 | - | - | 8% of 1491 | +72527% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 514 | 501 | -1% | -0% | 438 | -11% | -1% | 0 | - | - | 10% of 501 | +208094% |
| pass | 1027 | 988 | -15% | -2% | 819 | -18% | -6% | 0 | - | - | 7% of 990 | +27% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 578 | 556 | -23% | -46% | 422 | -36% | -60% | 0 | - | - | 12% of 557 | +70% |
| yes | 963 | 933 | -3% | -0% | 835 | -5% | -1% | 0 | - | - | 5% of 934 | +109147% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 585 | 560 | -21% | -42% | 440 | -37% | -59% | 0 | - | - | 15% of 562 | +68% |
| yes | 956 | 929 | -4% | -0% | 817 | -4% | -1% | 0 | - | - | 3% of 929 | +111551% |
