# Coin tracker

Updated 2026-12-27 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18827 (each once, at first sight)
- Scam filter: 12937 pass, 5890 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4940 | 4934 | -18% | -8% | 4906 | -30% | -33% | 4828 | -35% | -49% | 22% of 4934 | +18635% |
| soltracker | 12956 | 12921 | -19% | -51% | 12801 | -33% | -60% | 12479 | -36% | -64% | 16% of 12928 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18827 | 18782 | -18% | -44% | 18637 | -31% | -57% | 18243 | -35% | -63% | 18% of 18793 | +4979% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5890 | 5876 | -14% | -40% | 5811 | -40% | -61% | 5675 | -42% | -65% | 23% of 5880 | +15775% |
| pass | 12937 | 12906 | -20% | -44% | 12826 | -28% | -56% | 12568 | -32% | -61% | 16% of 12913 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14515 | 14478 | -20% | -51% | 14352 | -34% | -61% | 14005 | -37% | -65% | 17% of 14486 | +101% |
| yes | 4312 | 4304 | -10% | -2% | 4285 | -23% | -10% | 4238 | -28% | -19% | 24% of 4307 | +21321% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13861 | 13822 | -18% | -49% | 13705 | -32% | -59% | 13389 | -35% | -63% | 17% of 13833 | +101% |
| yes | 4940 | 4934 | -18% | -8% | 4906 | -30% | -33% | 4828 | -35% | -49% | 22% of 4934 | +18635% |
