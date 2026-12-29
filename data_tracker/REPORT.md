# Coin tracker

Updated 2026-12-29 03:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19553 (each once, at first sight)
- Scam filter: 13393 pass, 6160 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5091 | 5087 | -18% | -10% | 5061 | -31% | -36% | 4957 | -35% | -52% | 22% of 5087 | +18814% |
| soltracker | 13545 | 13524 | -19% | -51% | 13421 | -33% | -60% | 13025 | -36% | -64% | 16% of 13531 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19553 | 19524 | -18% | -44% | 19397 | -32% | -58% | 18906 | -35% | -63% | 18% of 19535 | +4982% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6160 | 6153 | -14% | -40% | 6114 | -40% | -61% | 5924 | -42% | -65% | 23% of 6157 | +14998% |
| pass | 13393 | 13371 | -20% | -44% | 13283 | -28% | -56% | 12982 | -32% | -62% | 16% of 13378 | +371% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15140 | 15117 | -20% | -51% | 15008 | -34% | -61% | 14586 | -38% | -65% | 17% of 15125 | +100% |
| yes | 4413 | 4407 | -11% | -2% | 4389 | -24% | -10% | 4320 | -28% | -20% | 24% of 4410 | +21680% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14436 | 14411 | -18% | -49% | 14310 | -32% | -59% | 13923 | -35% | -63% | 17% of 14422 | +100% |
| yes | 5091 | 5087 | -18% | -10% | 5061 | -31% | -36% | 4957 | -35% | -52% | 22% of 5087 | +18814% |
