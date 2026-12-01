# Coin tracker

Updated 2026-12-01 20:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2221 (each once, at first sight)
- Scam filter: 1521 pass, 700 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 256 | 245 | -21% | -22% | 208 | -47% | -56% | 113 | -52% | -68% | 28% of 247 | +53% |
| jup_trend | 1242 | 1226 | -7% | -0% | 1150 | -9% | -1% | 879 | -5% | +0% | 5% of 1226 | +79257% |
| soltracker | 783 | 764 | -20% | -46% | 672 | -36% | -59% | 391 | -36% | -61% | 12% of 764 | +70% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2221 | 2176 | -12% | -2% | 1979 | -21% | -7% | 1360 | -17% | -7% | 9% of 2178 | +46084% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 700 | 691 | -5% | -0% | 639 | -15% | -1% | 472 | -12% | -1% | 12% of 691 | +142652% |
| pass | 1521 | 1485 | -16% | -5% | 1340 | -24% | -13% | 888 | -19% | -12% | 8% of 1487 | +34% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 977 | 949 | -23% | -47% | 827 | -40% | -61% | 466 | -39% | -62% | 13% of 950 | +69% |
| yes | 1244 | 1227 | -4% | -0% | 1152 | -8% | -1% | 894 | -5% | +0% | 7% of 1228 | +79118% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 979 | 950 | -20% | -42% | 829 | -38% | -59% | 481 | -39% | -61% | 15% of 952 | +67% |
| yes | 1242 | 1226 | -7% | -0% | 1150 | -9% | -1% | 879 | -5% | +0% | 5% of 1226 | +79257% |
