# Coin tracker

Updated 2026-12-01 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1576 (each once, at first sight)
- Scam filter: 1051 pass, 525 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 140 | 133 | -28% | -33% | 107 | -46% | -51% | 0 | - | - | 30% of 135 | +44% |
| jup_trend | 971 | 956 | -4% | -0% | 857 | -5% | -1% | 0 | - | - | 4% of 956 | +106345% |
| soltracker | 500 | 485 | -20% | -44% | 382 | -35% | -58% | 0 | - | - | 12% of 485 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1576 | 1539 | -11% | -1% | 1324 | -16% | -3% | 0 | - | - | 8% of 1541 | +68858% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 525 | 514 | -2% | -0% | 457 | -12% | -1% | 0 | - | - | 11% of 514 | +199442% |
| pass | 1051 | 1025 | -15% | -2% | 867 | -18% | -6% | 0 | - | - | 7% of 1027 | +26% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 598 | 577 | -24% | -46% | 451 | -36% | -59% | 0 | - | - | 13% of 578 | +67% |
| yes | 978 | 962 | -3% | -0% | 873 | -6% | -1% | 0 | - | - | 5% of 963 | +104396% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 605 | 583 | -22% | -42% | 467 | -37% | -58% | 0 | - | - | 16% of 585 | +65% |
| yes | 971 | 956 | -4% | -0% | 857 | -5% | -1% | 0 | - | - | 4% of 956 | +106345% |
