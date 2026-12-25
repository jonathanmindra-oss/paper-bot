# Coin tracker

Updated 2026-12-25 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17621 (each once, at first sight)
- Scam filter: 12157 pass, 5464 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4703 | 4691 | -17% | -7% | 4665 | -29% | -29% | 4590 | -33% | -44% | 21% of 4691 | +19594% |
| soltracker | 11966 | 11928 | -18% | -51% | 11807 | -32% | -60% | 11477 | -34% | -64% | 16% of 11935 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17621 | 17569 | -17% | -43% | 17424 | -31% | -57% | 17020 | -34% | -62% | 18% of 17580 | +5321% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5464 | 5445 | -13% | -38% | 5379 | -39% | -60% | 5228 | -40% | -65% | 23% of 5449 | +17035% |
| pass | 12157 | 12124 | -19% | -44% | 12045 | -27% | -56% | 11792 | -31% | -61% | 16% of 12131 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13461 | 13421 | -19% | -51% | 13292 | -33% | -61% | 12943 | -36% | -65% | 17% of 13429 | +104% |
| yes | 4160 | 4148 | -10% | -2% | 4132 | -23% | -9% | 4077 | -27% | -18% | 23% of 4151 | +22107% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12892 | 12852 | -17% | -49% | 12733 | -31% | -59% | 12404 | -34% | -63% | 17% of 12863 | +104% |
| yes | 4703 | 4691 | -17% | -7% | 4665 | -29% | -29% | 4590 | -33% | -44% | 21% of 4691 | +19594% |
