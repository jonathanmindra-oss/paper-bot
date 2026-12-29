# Coin tracker

Updated 2026-12-29 15:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19814 (each once, at first sight)
- Scam filter: 13544 pass, 6270 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5143 | 5139 | -18% | -10% | 5116 | -31% | -37% | 5007 | -34% | -53% | 22% of 5139 | +18613% |
| soltracker | 13754 | 13723 | -19% | -51% | 13638 | -33% | -60% | 13259 | -36% | -64% | 16% of 13730 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19814 | 19775 | -18% | -43% | 19667 | -32% | -58% | 19188 | -35% | -63% | 18% of 19786 | +4915% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6270 | 6251 | -14% | -40% | 6209 | -40% | -61% | 6035 | -43% | -65% | 23% of 6255 | +14770% |
| pass | 13544 | 13524 | -20% | -44% | 13458 | -28% | -56% | 13153 | -32% | -61% | 16% of 13531 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15361 | 15330 | -20% | -51% | 15235 | -34% | -61% | 14831 | -38% | -65% | 17% of 15338 | +100% |
| yes | 4453 | 4445 | -11% | -2% | 4432 | -24% | -11% | 4357 | -27% | -20% | 24% of 4448 | +21471% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14645 | 14610 | -18% | -49% | 14525 | -32% | -59% | 14155 | -36% | -63% | 17% of 14621 | +100% |
| yes | 5143 | 5139 | -18% | -10% | 5116 | -31% | -37% | 5007 | -34% | -53% | 22% of 5139 | +18613% |
