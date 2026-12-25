# Coin tracker

Updated 2026-12-25 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17601 (each once, at first sight)
- Scam filter: 12145 pass, 5456 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4699 | 4691 | -17% | -7% | 4665 | -29% | -29% | 4590 | -33% | -44% | 21% of 4691 | +19594% |
| soltracker | 11949 | 11928 | -18% | -51% | 11798 | -32% | -60% | 11477 | -34% | -64% | 16% of 11935 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17601 | 17569 | -17% | -43% | 17415 | -31% | -57% | 17020 | -34% | -62% | 18% of 17580 | +5324% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5456 | 5445 | -13% | -38% | 5375 | -39% | -60% | 5228 | -40% | -65% | 23% of 5449 | +17048% |
| pass | 12145 | 12124 | -19% | -44% | 12040 | -27% | -56% | 11792 | -31% | -61% | 16% of 12131 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13444 | 13421 | -19% | -51% | 13283 | -33% | -61% | 12943 | -36% | -65% | 17% of 13429 | +104% |
| yes | 4157 | 4148 | -10% | -2% | 4132 | -23% | -9% | 4077 | -27% | -18% | 23% of 4151 | +22107% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12876 | 12852 | -17% | -49% | 12724 | -31% | -59% | 12404 | -34% | -63% | 17% of 12863 | +104% |
| yes | 4699 | 4691 | -17% | -7% | 4665 | -29% | -29% | 4590 | -33% | -44% | 21% of 4691 | +19594% |
