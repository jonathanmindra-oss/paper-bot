# Coin tracker

Updated 2026-12-28 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19044 (each once, at first sight)
- Scam filter: 13067 pass, 5977 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4986 | 4982 | -18% | -9% | 4957 | -31% | -34% | 4875 | -35% | -50% | 22% of 4982 | +18444% |
| soltracker | 13131 | 13109 | -19% | -51% | 13024 | -33% | -60% | 12656 | -36% | -64% | 16% of 13116 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19044 | 19014 | -18% | -44% | 18905 | -32% | -58% | 18462 | -35% | -63% | 18% of 19025 | +4909% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5977 | 5967 | -14% | -40% | 5923 | -40% | -61% | 5746 | -42% | -65% | 23% of 5971 | +15478% |
| pass | 13067 | 13047 | -20% | -44% | 12982 | -28% | -56% | 12716 | -32% | -61% | 16% of 13054 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14696 | 14672 | -20% | -51% | 14585 | -34% | -61% | 14197 | -37% | -65% | 17% of 14680 | +100% |
| yes | 4348 | 4342 | -10% | -2% | 4320 | -23% | -10% | 4265 | -28% | -19% | 24% of 4345 | +21149% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14032 | 14006 | -18% | -49% | 13922 | -32% | -59% | 13561 | -35% | -63% | 17% of 14017 | +101% |
| yes | 4986 | 4982 | -18% | -9% | 4957 | -31% | -34% | 4875 | -35% | -50% | 22% of 4982 | +18444% |
