# Coin tracker

Updated 2026-12-29 06:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19622 (each once, at first sight)
- Scam filter: 13429 pass, 6193 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5105 | 5099 | -18% | -10% | 5078 | -31% | -36% | 4976 | -34% | -52% | 22% of 5099 | +18751% |
| soltracker | 13600 | 13568 | -19% | -51% | 13484 | -33% | -60% | 13070 | -36% | -64% | 16% of 13575 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19622 | 19580 | -18% | -44% | 19475 | -32% | -58% | 18969 | -35% | -63% | 18% of 19591 | +4963% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6193 | 6170 | -14% | -40% | 6138 | -40% | -61% | 5945 | -42% | -65% | 23% of 6174 | +14940% |
| pass | 13429 | 13410 | -20% | -44% | 13337 | -28% | -56% | 13024 | -32% | -62% | 16% of 13417 | +370% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15196 | 15162 | -20% | -51% | 15075 | -34% | -61% | 14632 | -38% | -65% | 17% of 15170 | +100% |
| yes | 4426 | 4418 | -11% | -2% | 4400 | -24% | -10% | 4337 | -27% | -20% | 24% of 4421 | +21626% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14491 | 14455 | -18% | -49% | 14371 | -32% | -59% | 13967 | -36% | -63% | 17% of 14466 | +100% |
| yes | 5105 | 5099 | -18% | -10% | 5078 | -31% | -36% | 4976 | -34% | -52% | 22% of 5099 | +18751% |
