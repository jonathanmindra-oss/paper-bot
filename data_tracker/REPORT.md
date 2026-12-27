# Coin tracker

Updated 2026-12-27 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18766 (each once, at first sight)
- Scam filter: 12895 pass, 5871 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4931 | 4926 | -18% | -8% | 4890 | -30% | -33% | 4811 | -34% | -49% | 22% of 4926 | +18696% |
| soltracker | 12904 | 12859 | -19% | -51% | 12744 | -33% | -60% | 12432 | -36% | -64% | 16% of 12866 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18766 | 18712 | -18% | -43% | 18565 | -31% | -57% | 18179 | -35% | -63% | 18% of 18723 | +4998% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5871 | 5849 | -14% | -40% | 5784 | -40% | -61% | 5658 | -42% | -65% | 23% of 5853 | +15848% |
| pass | 12895 | 12863 | -20% | -44% | 12781 | -28% | -56% | 12521 | -32% | -61% | 16% of 12870 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14462 | 14417 | -20% | -51% | 14288 | -34% | -61% | 13950 | -37% | -65% | 17% of 14425 | +101% |
| yes | 4304 | 4295 | -10% | -2% | 4277 | -23% | -10% | 4229 | -28% | -19% | 24% of 4298 | +21361% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13809 | 13760 | -18% | -49% | 13649 | -32% | -59% | 13342 | -35% | -63% | 17% of 13771 | +101% |
| yes | 4931 | 4926 | -18% | -8% | 4890 | -30% | -33% | 4811 | -34% | -49% | 22% of 4926 | +18696% |
