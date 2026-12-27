# Coin tracker

Updated 2026-12-27 19:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18703 (each once, at first sight)
- Scam filter: 12858 pass, 5845 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4918 | 4912 | -18% | -8% | 4884 | -30% | -33% | 4799 | -34% | -48% | 22% of 4912 | +18719% |
| soltracker | 12854 | 12816 | -19% | -51% | 12716 | -33% | -60% | 12390 | -36% | -64% | 16% of 12823 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18703 | 18657 | -18% | -43% | 18531 | -31% | -57% | 18127 | -35% | -63% | 18% of 18668 | +5007% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5845 | 5823 | -14% | -40% | 5773 | -40% | -61% | 5639 | -42% | -65% | 23% of 5827 | +15878% |
| pass | 12858 | 12834 | -20% | -44% | 12758 | -28% | -56% | 12488 | -32% | -61% | 16% of 12841 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14408 | 14369 | -20% | -51% | 14258 | -34% | -61% | 13902 | -37% | -65% | 17% of 14377 | +102% |
| yes | 4295 | 4288 | -10% | -2% | 4273 | -23% | -10% | 4225 | -27% | -19% | 24% of 4291 | +21380% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13759 | 13719 | -18% | -49% | 13621 | -32% | -59% | 13302 | -35% | -63% | 17% of 13730 | +102% |
| yes | 4918 | 4912 | -18% | -8% | 4884 | -30% | -33% | 4799 | -34% | -48% | 22% of 4912 | +18719% |
