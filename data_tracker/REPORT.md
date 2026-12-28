# Coin tracker

Updated 2026-12-28 15:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19199 (each once, at first sight)
- Scam filter: 13161 pass, 6038 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5010 | 5001 | -18% | -9% | 4986 | -31% | -34% | 4898 | -35% | -51% | 22% of 5001 | +18338% |
| soltracker | 13263 | 13216 | -19% | -51% | 13126 | -33% | -60% | 12767 | -36% | -64% | 16% of 13223 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19199 | 19139 | -18% | -44% | 19035 | -32% | -58% | 18595 | -35% | -63% | 18% of 19150 | +4877% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6038 | 6008 | -14% | -40% | 5973 | -40% | -61% | 5796 | -42% | -65% | 23% of 6012 | +15349% |
| pass | 13161 | 13131 | -20% | -44% | 13062 | -28% | -56% | 12799 | -32% | -61% | 16% of 13138 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14839 | 14785 | -20% | -51% | 14690 | -34% | -61% | 14314 | -37% | -65% | 17% of 14793 | +100% |
| yes | 4360 | 4354 | -11% | -2% | 4345 | -23% | -10% | 4281 | -28% | -19% | 24% of 4357 | +21028% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14163 | 14112 | -18% | -49% | 14023 | -32% | -59% | 13671 | -35% | -63% | 17% of 14123 | +100% |
| yes | 5010 | 5001 | -18% | -9% | 4986 | -31% | -34% | 4898 | -35% | -51% | 22% of 5001 | +18338% |
