# Coin tracker

Updated 2026-12-01 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1606 (each once, at first sight)
- Scam filter: 1070 pass, 536 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 140 | 136 | -24% | -34% | 113 | -47% | -55% | 0 | - | - | 30% of 138 | +47% |
| jup_trend | 983 | 968 | -4% | -0% | 879 | -5% | -1% | 0 | - | - | 4% of 968 | +103684% |
| soltracker | 518 | 495 | -21% | -44% | 391 | -35% | -58% | 0 | - | - | 12% of 495 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1606 | 1564 | -11% | -1% | 1360 | -16% | -3% | 0 | - | - | 8% of 1566 | +67037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 536 | 523 | -3% | -0% | 472 | -12% | -1% | 0 | - | - | 11% of 523 | +193104% |
| pass | 1070 | 1041 | -15% | -3% | 888 | -19% | -6% | 0 | - | - | 7% of 1043 | +28% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 617 | 590 | -25% | -47% | 466 | -37% | -59% | 0 | - | - | 13% of 591 | +67% |
| yes | 989 | 974 | -2% | -0% | 894 | -6% | -1% | 0 | - | - | 5% of 975 | +101945% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 623 | 596 | -21% | -43% | 481 | -37% | -58% | 0 | - | - | 16% of 598 | +65% |
| yes | 983 | 968 | -4% | -0% | 879 | -5% | -1% | 0 | - | - | 4% of 968 | +103684% |
