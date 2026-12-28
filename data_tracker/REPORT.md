# Coin tracker

Updated 2026-12-28 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18864 (each once, at first sight)
- Scam filter: 12954 pass, 5910 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4949 | 4941 | -18% | -8% | 4913 | -30% | -33% | 4838 | -35% | -49% | 22% of 4941 | +18609% |
| soltracker | 12986 | 12959 | -19% | -51% | 12830 | -33% | -60% | 12515 | -36% | -64% | 16% of 12966 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18864 | 18827 | -18% | -44% | 18672 | -31% | -58% | 18288 | -35% | -63% | 18% of 18838 | +4970% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5910 | 5893 | -14% | -40% | 5829 | -40% | -61% | 5691 | -42% | -65% | 23% of 5897 | +15726% |
| pass | 12954 | 12934 | -20% | -44% | 12843 | -28% | -56% | 12597 | -32% | -61% | 16% of 12941 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14546 | 14517 | -20% | -51% | 14383 | -34% | -61% | 14043 | -37% | -65% | 17% of 14525 | +101% |
| yes | 4318 | 4310 | -10% | -2% | 4289 | -23% | -10% | 4245 | -28% | -19% | 24% of 4313 | +21301% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13889 | 13860 | -18% | -49% | 13733 | -32% | -59% | 13424 | -35% | -63% | 17% of 13871 | +101% |
| yes | 4949 | 4941 | -18% | -8% | 4913 | -30% | -33% | 4838 | -35% | -49% | 22% of 4941 | +18609% |
