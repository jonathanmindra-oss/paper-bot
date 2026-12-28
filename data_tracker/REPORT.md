# Coin tracker

Updated 2026-12-28 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18966 (each once, at first sight)
- Scam filter: 13021 pass, 5945 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4973 | 4968 | -18% | -9% | 4940 | -30% | -33% | 4867 | -35% | -50% | 22% of 4968 | +18507% |
| soltracker | 13066 | 13044 | -19% | -51% | 12951 | -33% | -60% | 12600 | -36% | -64% | 16% of 13051 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18966 | 18935 | -18% | -44% | 18818 | -32% | -58% | 18399 | -35% | -63% | 18% of 18946 | +4932% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5945 | 5935 | -14% | -40% | 5886 | -40% | -61% | 5724 | -42% | -65% | 23% of 5939 | +15575% |
| pass | 13021 | 13000 | -20% | -44% | 12932 | -28% | -56% | 12675 | -32% | -61% | 16% of 13007 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14627 | 14605 | -21% | -51% | 14509 | -34% | -61% | 14138 | -37% | -65% | 17% of 14613 | +101% |
| yes | 4339 | 4330 | -10% | -2% | 4309 | -23% | -10% | 4261 | -28% | -19% | 24% of 4333 | +21203% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13967 | 13941 | -18% | -49% | 13852 | -32% | -59% | 13506 | -35% | -63% | 17% of 13952 | +101% |
| yes | 4973 | 4968 | -18% | -9% | 4940 | -30% | -33% | 4867 | -35% | -50% | 22% of 4968 | +18507% |
