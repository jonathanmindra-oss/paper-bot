# Coin tracker

Updated 2026-12-30 19:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20548 (each once, at first sight)
- Scam filter: 14017 pass, 6531 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5307 | 5299 | -18% | -11% | 5268 | -31% | -40% | 5172 | -35% | -56% | 23% of 5299 | +18079% |
| soltracker | 14332 | 14302 | -20% | -51% | 14206 | -34% | -60% | 13870 | -37% | -64% | 16% of 14309 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20548 | 20506 | -18% | -44% | 20380 | -32% | -58% | 19952 | -36% | -63% | 18% of 20517 | +4746% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6531 | 6520 | -15% | -40% | 6476 | -40% | -61% | 6326 | -43% | -65% | 23% of 6524 | +14164% |
| pass | 14017 | 13986 | -20% | -44% | 13904 | -29% | -56% | 13626 | -32% | -62% | 16% of 13993 | +358% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15978 | 15947 | -21% | -51% | 15841 | -35% | -61% | 15479 | -38% | -65% | 17% of 15955 | +99% |
| yes | 4570 | 4559 | -11% | -2% | 4539 | -24% | -12% | 4473 | -28% | -21% | 24% of 4562 | +20967% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15215 | 15181 | -19% | -48% | 15086 | -33% | -59% | 14754 | -36% | -63% | 17% of 15192 | +99% |
| yes | 5307 | 5299 | -18% | -11% | 5268 | -31% | -40% | 5172 | -35% | -56% | 23% of 5299 | +18079% |
