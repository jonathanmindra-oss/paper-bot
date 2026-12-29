# Coin tracker

Updated 2026-12-29 23:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20099 (each once, at first sight)
- Scam filter: 13724 pass, 6375 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5207 | 5199 | -18% | -10% | 5160 | -31% | -37% | 5077 | -35% | -55% | 23% of 5199 | +18455% |
| soltracker | 13979 | 13961 | -19% | -51% | 13812 | -33% | -60% | 13485 | -37% | -64% | 16% of 13968 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20099 | 20069 | -18% | -44% | 19883 | -32% | -58% | 19475 | -36% | -63% | 18% of 20080 | +4863% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6375 | 6368 | -14% | -40% | 6295 | -40% | -61% | 6139 | -43% | -65% | 23% of 6372 | +14569% |
| pass | 13724 | 13701 | -20% | -44% | 13588 | -28% | -56% | 13336 | -32% | -61% | 16% of 13708 | +365% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15598 | 15574 | -20% | -51% | 15420 | -34% | -61% | 15076 | -38% | -65% | 17% of 15582 | +99% |
| yes | 4501 | 4495 | -11% | -2% | 4463 | -24% | -11% | 4399 | -27% | -20% | 24% of 4498 | +21323% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14866 | 14844 | -18% | -49% | 14697 | -32% | -59% | 14372 | -36% | -63% | 17% of 14855 | +100% |
| yes | 5207 | 5199 | -18% | -10% | 5160 | -31% | -37% | 5077 | -35% | -55% | 23% of 5199 | +18455% |
