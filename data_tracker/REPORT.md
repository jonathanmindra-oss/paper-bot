# Coin tracker

Updated 2026-12-28 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18894 (each once, at first sight)
- Scam filter: 12973 pass, 5921 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4953 | 4951 | -18% | -9% | 4927 | -30% | -33% | 4847 | -35% | -49% | 22% of 4951 | +18556% |
| soltracker | 13013 | 12986 | -19% | -51% | 12882 | -33% | -60% | 12547 | -36% | -64% | 16% of 12993 | +104% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18894 | 18862 | -18% | -44% | 18736 | -32% | -58% | 18329 | -35% | -63% | 18% of 18873 | +4953% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5921 | 5909 | -14% | -40% | 5862 | -40% | -61% | 5700 | -42% | -65% | 23% of 5913 | +15638% |
| pass | 12973 | 12953 | -20% | -44% | 12874 | -28% | -56% | 12629 | -32% | -61% | 16% of 12960 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14573 | 14545 | -20% | -51% | 14438 | -34% | -61% | 14077 | -37% | -65% | 17% of 14553 | +101% |
| yes | 4321 | 4317 | -10% | -2% | 4298 | -23% | -10% | 4252 | -28% | -19% | 24% of 4320 | +21257% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13915 | 13885 | -18% | -49% | 13783 | -32% | -59% | 13456 | -35% | -63% | 17% of 13896 | +101% |
| yes | 4953 | 4951 | -18% | -9% | 4927 | -30% | -33% | 4847 | -35% | -49% | 22% of 4951 | +18556% |
