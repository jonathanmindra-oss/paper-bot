# Coin tracker

Updated 2026-12-26 16:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18042 (each once, at first sight)
- Scam filter: 12441 pass, 5601 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4786 | 4779 | -17% | -7% | 4764 | -30% | -31% | 4673 | -34% | -45% | 22% of 4779 | +19189% |
| soltracker | 12312 | 12279 | -19% | -51% | 12183 | -32% | -60% | 11840 | -35% | -64% | 16% of 12286 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18042 | 17998 | -17% | -43% | 17890 | -31% | -57% | 17465 | -34% | -62% | 18% of 18009 | +5184% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5601 | 5585 | -13% | -39% | 5553 | -39% | -61% | 5406 | -41% | -65% | 23% of 5589 | +16504% |
| pass | 12441 | 12413 | -19% | -44% | 12337 | -27% | -56% | 12059 | -31% | -61% | 16% of 12420 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13823 | 13787 | -20% | -51% | 13688 | -33% | -61% | 13327 | -36% | -65% | 17% of 13795 | +103% |
| yes | 4219 | 4211 | -11% | -2% | 4202 | -23% | -9% | 4138 | -27% | -18% | 23% of 4214 | +21741% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13230 | 13193 | -18% | -49% | 13100 | -31% | -59% | 12766 | -34% | -63% | 17% of 13204 | +103% |
| yes | 4786 | 4779 | -17% | -7% | 4764 | -30% | -31% | 4673 | -34% | -45% | 22% of 4779 | +19189% |
