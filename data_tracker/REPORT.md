# Coin tracker

Updated 2026-12-28 06:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18979 (each once, at first sight)
- Scam filter: 13030 pass, 5949 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4978 | 4973 | -18% | -9% | 4948 | -30% | -34% | 4871 | -35% | -50% | 22% of 4973 | +18478% |
| soltracker | 13074 | 13059 | -19% | -51% | 12972 | -33% | -60% | 12618 | -36% | -64% | 16% of 13066 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18979 | 18955 | -18% | -44% | 18846 | -32% | -58% | 18421 | -35% | -63% | 18% of 18966 | +4925% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5949 | 5941 | -14% | -40% | 5900 | -40% | -61% | 5730 | -42% | -65% | 23% of 5945 | +15538% |
| pass | 13030 | 13014 | -20% | -44% | 12946 | -28% | -56% | 12691 | -32% | -61% | 16% of 13021 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14637 | 14619 | -21% | -51% | 14531 | -34% | -61% | 14158 | -37% | -65% | 17% of 14627 | +101% |
| yes | 4342 | 4336 | -10% | -2% | 4315 | -23% | -10% | 4263 | -28% | -19% | 24% of 4339 | +21174% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13975 | 13956 | -18% | -49% | 13872 | -32% | -59% | 13524 | -35% | -63% | 17% of 13967 | +101% |
| yes | 4978 | 4973 | -18% | -9% | 4948 | -30% | -34% | 4871 | -35% | -50% | 22% of 4973 | +18478% |
