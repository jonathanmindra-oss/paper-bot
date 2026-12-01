# Coin tracker

Updated 2026-12-01 06:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1755 (each once, at first sight)
- Scam filter: 1178 pass, 577 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 161 | 150 | -25% | -29% | 133 | -48% | -60% | 35 | -40% | -63% | 30% of 152 | +49% |
| jup_trend | 1055 | 1027 | -5% | -0% | 958 | -8% | -1% | 386 | -4% | +0% | 4% of 1027 | +95137% |
| soltracker | 576 | 561 | -22% | -45% | 485 | -32% | -58% | 115 | -14% | -62% | 12% of 561 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1755 | 1701 | -12% | -1% | 1541 | -18% | -4% | 530 | -8% | -2% | 9% of 1703 | +59169% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 577 | 564 | -4% | -0% | 514 | -12% | -1% | 196 | -2% | -0% | 11% of 564 | +177330% |
| pass | 1178 | 1137 | -15% | -3% | 1027 | -20% | -8% | 334 | -12% | -7% | 7% of 1139 | +31% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 702 | 674 | -25% | -49% | 578 | -35% | -60% | 136 | -20% | -63% | 13% of 675 | +67% |
| yes | 1053 | 1027 | -2% | -0% | 963 | -7% | -1% | 394 | -4% | +0% | 5% of 1028 | +94642% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 700 | 674 | -22% | -44% | 583 | -34% | -58% | 144 | -19% | -62% | 16% of 676 | +65% |
| yes | 1055 | 1027 | -5% | -0% | 958 | -8% | -1% | 386 | -4% | +0% | 4% of 1027 | +95137% |
