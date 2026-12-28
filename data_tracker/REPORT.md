# Coin tracker

Updated 2026-12-28 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18978 (each once, at first sight)
- Scam filter: 13030 pass, 5948 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4977 | 4970 | -18% | -9% | 4946 | -30% | -34% | 4870 | -35% | -50% | 22% of 4970 | +18485% |
| soltracker | 13074 | 13052 | -19% | -51% | 12972 | -33% | -60% | 12606 | -36% | -64% | 16% of 13059 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18978 | 18945 | -18% | -44% | 18844 | -32% | -58% | 18408 | -35% | -63% | 18% of 18956 | +4925% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5948 | 5938 | -14% | -40% | 5899 | -40% | -61% | 5725 | -42% | -65% | 23% of 5942 | +15540% |
| pass | 13030 | 13007 | -20% | -44% | 12945 | -28% | -56% | 12683 | -32% | -61% | 16% of 13014 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14637 | 14612 | -21% | -51% | 14531 | -34% | -61% | 14145 | -37% | -65% | 17% of 14620 | +101% |
| yes | 4341 | 4333 | -10% | -2% | 4313 | -23% | -10% | 4263 | -28% | -19% | 24% of 4336 | +21183% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13975 | 13949 | -18% | -49% | 13872 | -32% | -59% | 13512 | -35% | -63% | 17% of 13960 | +101% |
| yes | 4977 | 4970 | -18% | -9% | 4946 | -30% | -34% | 4870 | -35% | -50% | 22% of 4970 | +18485% |
