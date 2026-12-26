# Coin tracker

Updated 2026-12-26 07:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17837 (each once, at first sight)
- Scam filter: 12303 pass, 5534 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4757 | 4753 | -17% | -7% | 4728 | -29% | -30% | 4636 | -34% | -44% | 22% of 4753 | +19334% |
| soltracker | 12131 | 12106 | -18% | -51% | 12028 | -32% | -60% | 11673 | -34% | -64% | 16% of 12113 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17837 | 17804 | -17% | -43% | 17702 | -31% | -57% | 17261 | -34% | -62% | 18% of 17815 | +5238% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5534 | 5521 | -13% | -38% | 5482 | -39% | -61% | 5324 | -40% | -65% | 23% of 5525 | +16716% |
| pass | 12303 | 12283 | -19% | -44% | 12220 | -27% | -56% | 11937 | -31% | -61% | 16% of 12290 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13636 | 13609 | -19% | -51% | 13527 | -33% | -61% | 13147 | -36% | -65% | 17% of 13617 | +103% |
| yes | 4201 | 4195 | -10% | -2% | 4175 | -23% | -9% | 4114 | -27% | -18% | 23% of 4198 | +21881% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13054 | 13025 | -17% | -49% | 12948 | -31% | -59% | 12599 | -34% | -63% | 17% of 13036 | +103% |
| yes | 4757 | 4753 | -17% | -7% | 4728 | -29% | -30% | 4636 | -34% | -44% | 22% of 4753 | +19334% |
