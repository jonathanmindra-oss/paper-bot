# Coin tracker

Updated 2026-12-30 12:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20377 (each once, at first sight)
- Scam filter: 13900 pass, 6477 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5263 | 5259 | -18% | -11% | 5243 | -31% | -39% | 5131 | -35% | -56% | 23% of 5259 | +18165% |
| soltracker | 14204 | 14183 | -20% | -51% | 14101 | -33% | -60% | 13691 | -37% | -64% | 16% of 14190 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20377 | 20348 | -18% | -44% | 20251 | -32% | -58% | 19735 | -36% | -63% | 18% of 20359 | +4775% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6477 | 6465 | -15% | -40% | 6425 | -40% | -61% | 6233 | -43% | -65% | 23% of 6469 | +14276% |
| pass | 13900 | 13883 | -20% | -44% | 13826 | -29% | -56% | 13502 | -32% | -61% | 16% of 13890 | +359% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15838 | 15815 | -21% | -51% | 15727 | -35% | -61% | 15294 | -38% | -65% | 17% of 15823 | +99% |
| yes | 4539 | 4533 | -11% | -2% | 4524 | -24% | -12% | 4441 | -28% | -21% | 24% of 4536 | +21036% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15088 | 15063 | -18% | -49% | 14982 | -33% | -59% | 14578 | -36% | -63% | 17% of 15074 | +99% |
| yes | 5263 | 5259 | -18% | -11% | 5243 | -31% | -39% | 5131 | -35% | -56% | 23% of 5259 | +18165% |
