# Coin tracker

Updated 2026-12-28 08:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19025 (each once, at first sight)
- Scam filter: 13054 pass, 5971 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4982 | 4978 | -18% | -9% | 4953 | -30% | -34% | 4874 | -35% | -50% | 22% of 4978 | +18459% |
| soltracker | 13116 | 13089 | -19% | -51% | 13008 | -33% | -60% | 12639 | -36% | -64% | 16% of 13096 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19025 | 18990 | -18% | -44% | 18885 | -32% | -58% | 18445 | -35% | -63% | 18% of 19001 | +4915% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5971 | 5956 | -14% | -40% | 5917 | -40% | -61% | 5741 | -42% | -65% | 23% of 5960 | +15493% |
| pass | 13054 | 13034 | -20% | -45% | 12968 | -28% | -56% | 12704 | -32% | -61% | 16% of 13041 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14680 | 14651 | -21% | -51% | 14567 | -34% | -61% | 14180 | -37% | -65% | 17% of 14659 | +100% |
| yes | 4345 | 4339 | -10% | -2% | 4318 | -23% | -10% | 4265 | -28% | -19% | 24% of 4342 | +21159% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14017 | 13986 | -18% | -49% | 13906 | -32% | -59% | 13545 | -35% | -63% | 17% of 13997 | +101% |
| yes | 4982 | 4978 | -18% | -9% | 4953 | -30% | -34% | 4874 | -35% | -50% | 22% of 4978 | +18459% |
