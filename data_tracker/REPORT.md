# Coin tracker

Updated 2026-12-01 02:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1623 (each once, at first sight)
- Scam filter: 1084 pass, 539 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 140 | 138 | -25% | -34% | 113 | -47% | -55% | 0 | - | - | 31% of 140 | +47% |
| jup_trend | 988 | 971 | -4% | -0% | 886 | -5% | -1% | 0 | - | - | 4% of 971 | +102865% |
| soltracker | 530 | 500 | -21% | -44% | 391 | -35% | -58% | 0 | - | - | 12% of 500 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1623 | 1574 | -11% | -1% | 1367 | -17% | -3% | 0 | - | - | 8% of 1576 | +66693% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 539 | 525 | -3% | -0% | 473 | -12% | -1% | 0 | - | - | 11% of 525 | +192696% |
| pass | 1084 | 1049 | -15% | -3% | 894 | -19% | -6% | 0 | - | - | 7% of 1051 | +28% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 631 | 597 | -25% | -47% | 467 | -37% | -60% | 0 | - | - | 13% of 598 | +66% |
| yes | 992 | 977 | -2% | -0% | 900 | -6% | -1% | 0 | - | - | 5% of 978 | +101265% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 635 | 603 | -22% | -43% | 481 | -37% | -58% | 0 | - | - | 16% of 605 | +65% |
| yes | 988 | 971 | -4% | -0% | 886 | -5% | -1% | 0 | - | - | 4% of 971 | +102865% |
