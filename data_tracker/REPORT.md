# Coin tracker

Updated 2026-12-23 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16360 (each once, at first sight)
- Scam filter: 11394 pass, 4966 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4456 | 4448 | -17% | -5% | 4418 | -29% | -24% | 4315 | -32% | -38% | 21% of 4448 | +20684% |
| soltracker | 10942 | 10899 | -17% | -51% | 10765 | -31% | -60% | 10394 | -33% | -64% | 16% of 10906 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16360 | 16305 | -17% | -41% | 16142 | -30% | -57% | 15672 | -33% | -62% | 18% of 16316 | +5736% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4966 | 4939 | -12% | -36% | 4864 | -38% | -60% | 4698 | -39% | -65% | 23% of 4943 | +18827% |
| pass | 11394 | 11366 | -18% | -43% | 11278 | -26% | -55% | 10974 | -30% | -61% | 16% of 11373 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12367 | 12322 | -19% | -51% | 12181 | -32% | -61% | 11782 | -35% | -65% | 17% of 12330 | +104% |
| yes | 3993 | 3983 | -10% | -1% | 3961 | -23% | -8% | 3890 | -26% | -16% | 23% of 3986 | +23057% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11878 | 11831 | -16% | -48% | 11698 | -30% | -59% | 11331 | -33% | -63% | 17% of 11842 | +104% |
| yes | 4456 | 4448 | -17% | -5% | 4418 | -29% | -24% | 4315 | -32% | -38% | 21% of 4448 | +20684% |
