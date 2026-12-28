# Coin tracker

Updated 2026-12-28 11:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19076 (each once, at first sight)
- Scam filter: 13086 pass, 5990 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4990 | 4987 | -18% | -9% | 4970 | -30% | -34% | 4879 | -35% | -50% | 22% of 4987 | +18397% |
| soltracker | 13159 | 13131 | -19% | -51% | 13054 | -33% | -60% | 12675 | -36% | -64% | 16% of 13138 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19076 | 19041 | -18% | -44% | 18947 | -32% | -58% | 18485 | -35% | -63% | 18% of 19052 | +4899% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5990 | 5975 | -14% | -40% | 5938 | -40% | -61% | 5756 | -42% | -65% | 23% of 5979 | +15439% |
| pass | 13086 | 13066 | -20% | -44% | 13009 | -28% | -56% | 12729 | -32% | -61% | 16% of 13073 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14726 | 14696 | -20% | -51% | 14614 | -34% | -61% | 14216 | -37% | -65% | 17% of 14704 | +100% |
| yes | 4350 | 4345 | -11% | -2% | 4333 | -23% | -10% | 4269 | -28% | -19% | 24% of 4348 | +21086% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14060 | 14028 | -18% | -49% | 13951 | -32% | -59% | 13580 | -35% | -63% | 17% of 14039 | +100% |
| yes | 4990 | 4987 | -18% | -9% | 4970 | -30% | -34% | 4879 | -35% | -50% | 22% of 4987 | +18397% |
