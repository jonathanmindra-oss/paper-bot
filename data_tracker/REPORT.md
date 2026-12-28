# Coin tracker

Updated 2026-12-28 08:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19034 (each once, at first sight)
- Scam filter: 13060 pass, 5974 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4983 | 4980 | -18% | -9% | 4955 | -31% | -34% | 4874 | -35% | -50% | 22% of 4980 | +18452% |
| soltracker | 13124 | 13099 | -19% | -51% | 13008 | -33% | -60% | 12652 | -36% | -64% | 16% of 13106 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19034 | 19002 | -18% | -44% | 18887 | -32% | -58% | 18458 | -35% | -63% | 18% of 19013 | +4914% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5974 | 5961 | -14% | -40% | 5917 | -40% | -61% | 5744 | -42% | -65% | 23% of 5965 | +15493% |
| pass | 13060 | 13041 | -20% | -44% | 12970 | -28% | -56% | 12714 | -32% | -61% | 16% of 13048 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14688 | 14662 | -21% | -51% | 14568 | -34% | -61% | 14193 | -37% | -65% | 17% of 14670 | +100% |
| yes | 4346 | 4340 | -10% | -2% | 4319 | -23% | -10% | 4265 | -28% | -19% | 24% of 4343 | +21154% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14025 | 13996 | -18% | -49% | 13906 | -32% | -59% | 13558 | -35% | -63% | 17% of 14007 | +101% |
| yes | 4983 | 4980 | -18% | -9% | 4955 | -31% | -34% | 4874 | -35% | -50% | 22% of 4980 | +18452% |
