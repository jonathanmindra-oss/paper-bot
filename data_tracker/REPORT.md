# Coin tracker

Updated 2026-12-28 00:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18853 (each once, at first sight)
- Scam filter: 12950 pass, 5903 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4946 | 4939 | -18% | -8% | 4912 | -30% | -33% | 4832 | -35% | -49% | 22% of 4939 | +18612% |
| soltracker | 12977 | 12949 | -19% | -51% | 12818 | -33% | -60% | 12497 | -36% | -64% | 16% of 12956 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18853 | 18815 | -18% | -44% | 18659 | -31% | -58% | 18265 | -35% | -63% | 18% of 18826 | +4973% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5903 | 5886 | -14% | -40% | 5823 | -40% | -61% | 5682 | -42% | -65% | 23% of 5890 | +15742% |
| pass | 12950 | 12929 | -20% | -44% | 12836 | -28% | -56% | 12583 | -32% | -61% | 16% of 12936 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14537 | 14507 | -20% | -51% | 14371 | -34% | -61% | 14023 | -37% | -65% | 17% of 14515 | +101% |
| yes | 4316 | 4308 | -10% | -2% | 4288 | -23% | -10% | 4242 | -28% | -19% | 24% of 4311 | +21306% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13881 | 13850 | -18% | -49% | 13721 | -32% | -59% | 13407 | -35% | -63% | 17% of 13861 | +101% |
| yes | 4946 | 4939 | -18% | -8% | 4912 | -30% | -33% | 4832 | -35% | -49% | 22% of 4939 | +18612% |
