# Coin tracker

Updated 2026-12-29 05:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19605 (each once, at first sight)
- Scam filter: 13422 pass, 6183 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5101 | 5098 | -18% | -10% | 5074 | -31% | -36% | 4973 | -34% | -52% | 22% of 5098 | +18766% |
| soltracker | 13587 | 13558 | -19% | -51% | 13465 | -33% | -60% | 13062 | -36% | -64% | 16% of 13565 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19605 | 19569 | -18% | -44% | 19452 | -32% | -58% | 18958 | -35% | -63% | 18% of 19580 | +4968% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6183 | 6167 | -14% | -40% | 6127 | -40% | -61% | 5942 | -42% | -65% | 23% of 6171 | +14966% |
| pass | 13422 | 13402 | -20% | -44% | 13325 | -28% | -56% | 13016 | -32% | -62% | 16% of 13409 | +370% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15182 | 15152 | -20% | -51% | 15055 | -34% | -61% | 14622 | -38% | -65% | 17% of 15160 | +100% |
| yes | 4423 | 4417 | -11% | -2% | 4397 | -24% | -10% | 4336 | -27% | -20% | 24% of 4420 | +21641% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14478 | 14445 | -18% | -49% | 14352 | -32% | -59% | 13959 | -36% | -63% | 17% of 14456 | +100% |
| yes | 5101 | 5098 | -18% | -10% | 5074 | -31% | -36% | 4973 | -34% | -52% | 22% of 5098 | +18766% |
