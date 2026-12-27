# Coin tracker

Updated 2026-12-27 00:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18276 (each once, at first sight)
- Scam filter: 12590 pass, 5686 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4835 | 4828 | -17% | -8% | 4795 | -30% | -31% | 4723 | -34% | -47% | 22% of 4828 | +19065% |
| soltracker | 12501 | 12476 | -19% | -51% | 12374 | -33% | -60% | 12016 | -35% | -64% | 16% of 12483 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18276 | 18240 | -18% | -43% | 18107 | -31% | -57% | 17685 | -34% | -62% | 18% of 18251 | +5123% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5686 | 5674 | -13% | -39% | 5632 | -39% | -61% | 5478 | -41% | -65% | 23% of 5678 | +16274% |
| pass | 12590 | 12566 | -20% | -44% | 12475 | -28% | -56% | 12207 | -31% | -61% | 16% of 12573 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14030 | 14002 | -20% | -51% | 13885 | -34% | -61% | 13512 | -37% | -65% | 17% of 14010 | +102% |
| yes | 4246 | 4238 | -11% | -2% | 4222 | -23% | -9% | 4173 | -27% | -19% | 24% of 4241 | +21638% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13415 | 13386 | -18% | -49% | 13286 | -32% | -59% | 12936 | -35% | -63% | 17% of 13397 | +102% |
| yes | 4835 | 4828 | -17% | -8% | 4795 | -30% | -31% | 4723 | -34% | -47% | 22% of 4828 | +19065% |
