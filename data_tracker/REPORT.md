# Coin tracker

Updated 2026-12-01 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1625 (each once, at first sight)
- Scam filter: 1085 pass, 540 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 142 | 138 | -25% | -34% | 114 | -47% | -53% | 0 | - | - | 31% of 140 | +48% |
| jup_trend | 988 | 973 | -4% | -0% | 887 | -5% | -1% | 0 | - | - | 4% of 973 | +102749% |
| soltracker | 530 | 500 | -21% | -44% | 404 | -35% | -59% | 0 | - | - | 12% of 500 | +71% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1625 | 1576 | -11% | -1% | 1382 | -17% | -3% | 0 | - | - | 8% of 1578 | +65971% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 540 | 527 | -2% | -0% | 474 | -12% | -1% | 0 | - | - | 11% of 527 | +192290% |
| pass | 1085 | 1049 | -15% | -3% | 908 | -19% | -6% | 0 | - | - | 7% of 1051 | +29% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 632 | 597 | -25% | -47% | 482 | -37% | -60% | 0 | - | - | 13% of 598 | +69% |
| yes | 993 | 979 | -2% | -0% | 900 | -6% | -1% | 0 | - | - | 5% of 980 | +101265% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 637 | 603 | -22% | -43% | 495 | -37% | -58% | 0 | - | - | 16% of 605 | +67% |
| yes | 988 | 973 | -4% | -0% | 887 | -5% | -1% | 0 | - | - | 4% of 973 | +102749% |
