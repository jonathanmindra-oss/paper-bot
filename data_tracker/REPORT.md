# Coin tracker

Updated 2026-12-01 09:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1809 (each once, at first sight)
- Scam filter: 1213 pass, 596 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 171 | 167 | -25% | -28% | 140 | -46% | -58% | 44 | -45% | -63% | 29% of 169 | +56% |
| jup_trend | 1074 | 1066 | -4% | -0% | 988 | -8% | -1% | 507 | -4% | +0% | 4% of 1066 | +92249% |
| soltracker | 601 | 588 | -20% | -45% | 530 | -33% | -59% | 153 | -23% | -61% | 12% of 588 | +69% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1809 | 1784 | -11% | -1% | 1623 | -19% | -5% | 696 | -11% | -3% | 9% of 1786 | +56183% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 596 | 590 | -3% | -0% | 540 | -13% | -1% | 249 | -5% | -0% | 11% of 590 | +168796% |
| pass | 1213 | 1194 | -15% | -3% | 1083 | -21% | -9% | 447 | -14% | -7% | 8% of 1196 | +32% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 733 | 718 | -23% | -48% | 631 | -36% | -60% | 179 | -28% | -62% | 14% of 719 | +68% |
| yes | 1076 | 1066 | -2% | -0% | 992 | -7% | -1% | 517 | -5% | +0% | 5% of 1067 | +91877% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 735 | 718 | -21% | -43% | 635 | -35% | -58% | 189 | -27% | -61% | 16% of 720 | +67% |
| yes | 1074 | 1066 | -4% | -0% | 988 | -8% | -1% | 507 | -4% | +0% | 4% of 1066 | +92249% |
