# Coin tracker

Updated 2026-12-28 03:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18908 (each once, at first sight)
- Scam filter: 12984 pass, 5924 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4957 | 4952 | -18% | -9% | 4931 | -30% | -33% | 4852 | -35% | -49% | 22% of 4952 | +18541% |
| soltracker | 13023 | 12997 | -19% | -51% | 12899 | -33% | -60% | 12553 | -36% | -64% | 16% of 13004 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18908 | 18874 | -18% | -44% | 18757 | -32% | -58% | 18340 | -35% | -63% | 18% of 18885 | +4948% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5924 | 5912 | -14% | -40% | 5867 | -40% | -61% | 5702 | -42% | -65% | 23% of 5916 | +15625% |
| pass | 12984 | 12962 | -20% | -44% | 12890 | -28% | -56% | 12638 | -32% | -61% | 16% of 12969 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14585 | 14556 | -20% | -51% | 14456 | -34% | -61% | 14086 | -37% | -65% | 17% of 14564 | +101% |
| yes | 4323 | 4318 | -10% | -2% | 4301 | -23% | -10% | 4254 | -28% | -19% | 24% of 4321 | +21242% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13925 | 13896 | -18% | -49% | 13800 | -32% | -59% | 13462 | -35% | -63% | 17% of 13907 | +101% |
| yes | 4957 | 4952 | -18% | -9% | 4931 | -30% | -33% | 4852 | -35% | -49% | 22% of 4952 | +18541% |
