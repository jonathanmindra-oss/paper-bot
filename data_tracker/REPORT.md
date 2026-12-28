# Coin tracker

Updated 2026-12-28 13:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19120 (each once, at first sight)
- Scam filter: 13116 pass, 6004 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4995 | 4991 | -18% | -9% | 4978 | -30% | -34% | 4883 | -35% | -50% | 22% of 4991 | +18367% |
| soltracker | 13198 | 13163 | -19% | -51% | 13081 | -33% | -60% | 12717 | -36% | -64% | 16% of 13170 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19120 | 19077 | -18% | -44% | 18982 | -32% | -58% | 18531 | -35% | -63% | 18% of 19088 | +4890% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6004 | 5990 | -14% | -40% | 5954 | -40% | -61% | 5774 | -42% | -65% | 23% of 5994 | +15397% |
| pass | 13116 | 13087 | -20% | -44% | 13028 | -28% | -56% | 12757 | -32% | -61% | 16% of 13094 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14767 | 14730 | -20% | -51% | 14643 | -34% | -61% | 14259 | -37% | -65% | 17% of 14738 | +100% |
| yes | 4353 | 4347 | -11% | -2% | 4339 | -23% | -10% | 4272 | -28% | -19% | 24% of 4350 | +21057% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14099 | 14060 | -18% | -49% | 13978 | -32% | -59% | 13622 | -35% | -63% | 17% of 14071 | +100% |
| yes | 4995 | 4991 | -18% | -9% | 4978 | -30% | -34% | 4883 | -35% | -50% | 22% of 4991 | +18367% |
