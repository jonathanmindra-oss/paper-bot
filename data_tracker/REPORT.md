# Coin tracker

Updated 2026-12-01 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2116 (each once, at first sight)
- Scam filter: 1440 pass, 676 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 233 | 225 | -23% | -25% | 191 | -47% | -57% | 97 | -52% | -67% | 30% of 227 | +55% |
| jup_trend | 1202 | 1181 | -6% | -0% | 1093 | -9% | -1% | 794 | -4% | +0% | 5% of 1181 | +83389% |
| soltracker | 740 | 729 | -22% | -47% | 633 | -35% | -59% | 338 | -34% | -62% | 12% of 729 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2116 | 2078 | -13% | -2% | 1876 | -21% | -6% | 1213 | -16% | -6% | 10% of 2080 | +48613% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 676 | 665 | -5% | -0% | 617 | -15% | -1% | 419 | -12% | -1% | 12% of 665 | +147738% |
| pass | 1440 | 1413 | -16% | -4% | 1259 | -23% | -12% | 794 | -18% | -11% | 8% of 1415 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 913 | 894 | -24% | -48% | 778 | -39% | -61% | 402 | -38% | -63% | 14% of 895 | +72% |
| yes | 1203 | 1184 | -4% | -0% | 1098 | -8% | -1% | 811 | -5% | +0% | 6% of 1185 | +83008% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 914 | 897 | -22% | -43% | 783 | -37% | -59% | 419 | -38% | -63% | 15% of 899 | +70% |
| yes | 1202 | 1181 | -6% | -0% | 1093 | -9% | -1% | 794 | -4% | +0% | 5% of 1181 | +83389% |
