# Coin tracker

Updated 2026-12-01 01:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1575 (each once, at first sight)
- Scam filter: 1050 pass, 525 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 140 | 132 | -28% | -29% | 107 | -46% | -51% | 0 | - | - | 29% of 134 | +44% |
| jup_trend | 970 | 953 | -4% | -0% | 854 | -5% | -1% | 0 | - | - | 4% of 953 | +106718% |
| soltracker | 500 | 485 | -20% | -44% | 382 | -35% | -58% | 0 | - | - | 12% of 485 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1575 | 1535 | -11% | -1% | 1321 | -16% | -3% | 0 | - | - | 8% of 1537 | +69014% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 525 | 514 | -2% | -0% | 456 | -12% | -1% | 0 | - | - | 11% of 514 | +199880% |
| pass | 1050 | 1021 | -15% | -2% | 865 | -18% | -6% | 0 | - | - | 7% of 1023 | +26% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 597 | 577 | -24% | -46% | 451 | -36% | -59% | 0 | - | - | 13% of 578 | +67% |
| yes | 978 | 958 | -3% | -0% | 870 | -6% | -1% | 0 | - | - | 5% of 959 | +104756% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 605 | 582 | -22% | -42% | 467 | -37% | -58% | 0 | - | - | 15% of 584 | +65% |
| yes | 970 | 953 | -4% | -0% | 854 | -5% | -1% | 0 | - | - | 4% of 953 | +106718% |
