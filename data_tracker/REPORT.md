# Coin tracker

Updated 2026-12-28 04:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18946 (each once, at first sight)
- Scam filter: 13007 pass, 5939 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4968 | 4962 | -18% | -9% | 4936 | -30% | -33% | 4862 | -35% | -50% | 22% of 4962 | +18522% |
| soltracker | 13051 | 13022 | -19% | -51% | 12936 | -33% | -60% | 12582 | -35% | -64% | 16% of 13029 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18946 | 18908 | -18% | -44% | 18799 | -32% | -58% | 18377 | -35% | -63% | 18% of 18919 | +4937% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5939 | 5923 | -14% | -40% | 5879 | -40% | -61% | 5715 | -42% | -65% | 23% of 5927 | +15593% |
| pass | 13007 | 12985 | -20% | -44% | 12920 | -28% | -56% | 12662 | -32% | -61% | 16% of 12992 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14613 | 14583 | -20% | -51% | 14493 | -34% | -61% | 14118 | -37% | -65% | 17% of 14591 | +101% |
| yes | 4333 | 4325 | -10% | -2% | 4306 | -23% | -10% | 4259 | -28% | -19% | 24% of 4328 | +21218% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13952 | 13920 | -18% | -49% | 13837 | -32% | -59% | 13489 | -35% | -63% | 17% of 13931 | +101% |
| yes | 4968 | 4962 | -18% | -9% | 4936 | -30% | -33% | 4862 | -35% | -50% | 22% of 4962 | +18522% |
