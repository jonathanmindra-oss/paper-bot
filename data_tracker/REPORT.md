# Coin tracker

Updated 2026-12-30 11:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20359 (each once, at first sight)
- Scam filter: 13890 pass, 6469 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5259 | 5256 | -18% | -10% | 5242 | -31% | -39% | 5127 | -35% | -56% | 23% of 5256 | +18168% |
| soltracker | 14190 | 14165 | -20% | -51% | 14079 | -33% | -60% | 13676 | -37% | -64% | 16% of 14172 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20359 | 20327 | -18% | -44% | 20228 | -32% | -58% | 19716 | -36% | -63% | 18% of 20338 | +4781% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6469 | 6458 | -15% | -40% | 6416 | -40% | -61% | 6225 | -43% | -65% | 23% of 6462 | +14296% |
| pass | 13890 | 13869 | -20% | -44% | 13812 | -28% | -56% | 13491 | -32% | -61% | 16% of 13876 | +360% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15823 | 15795 | -21% | -51% | 15706 | -35% | -61% | 15277 | -38% | -65% | 17% of 15803 | +99% |
| yes | 4536 | 4532 | -11% | -2% | 4522 | -24% | -11% | 4439 | -28% | -21% | 24% of 4535 | +21045% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15074 | 15045 | -19% | -49% | 14960 | -33% | -59% | 14563 | -36% | -63% | 17% of 15056 | +99% |
| yes | 5259 | 5256 | -18% | -10% | 5242 | -31% | -39% | 5127 | -35% | -56% | 23% of 5256 | +18168% |
