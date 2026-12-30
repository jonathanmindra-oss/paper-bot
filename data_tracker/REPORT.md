# Coin tracker

Updated 2026-12-30 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20237 (each once, at first sight)
- Scam filter: 13817 pass, 6420 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5242 | 5240 | -18% | -10% | 5205 | -31% | -38% | 5101 | -35% | -56% | 23% of 5240 | +18296% |
| soltracker | 14084 | 14053 | -19% | -51% | 13974 | -33% | -60% | 13583 | -37% | -64% | 16% of 14060 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20237 | 20201 | -18% | -44% | 20088 | -32% | -58% | 19597 | -36% | -63% | 18% of 20212 | +4814% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6420 | 6406 | -14% | -40% | 6371 | -40% | -61% | 6180 | -43% | -65% | 23% of 6410 | +14397% |
| pass | 13817 | 13795 | -20% | -44% | 13717 | -29% | -56% | 13417 | -32% | -61% | 16% of 13802 | +362% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15712 | 15680 | -21% | -51% | 15591 | -35% | -61% | 15177 | -38% | -65% | 17% of 15688 | +99% |
| yes | 4525 | 4521 | -11% | -2% | 4497 | -24% | -11% | 4420 | -28% | -21% | 24% of 4524 | +21162% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14969 | 14935 | -18% | -48% | 14857 | -32% | -59% | 14470 | -36% | -63% | 17% of 14946 | +99% |
| yes | 5242 | 5240 | -18% | -10% | 5205 | -31% | -38% | 5101 | -35% | -56% | 23% of 5240 | +18296% |
