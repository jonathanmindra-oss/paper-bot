# Coin tracker

Updated 2026-12-26 09:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17864 (each once, at first sight)
- Scam filter: 12318 pass, 5546 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4759 | 4757 | -17% | -7% | 4735 | -29% | -30% | 4638 | -34% | -44% | 22% of 4757 | +19306% |
| soltracker | 12157 | 12124 | -18% | -51% | 12047 | -32% | -60% | 11692 | -35% | -64% | 16% of 12131 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17864 | 17826 | -17% | -43% | 17728 | -31% | -57% | 17282 | -34% | -62% | 18% of 17837 | +5231% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5546 | 5530 | -13% | -38% | 5493 | -39% | -61% | 5335 | -40% | -65% | 23% of 5534 | +16683% |
| pass | 12318 | 12296 | -19% | -44% | 12235 | -27% | -56% | 11947 | -31% | -61% | 16% of 12303 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13662 | 13628 | -19% | -51% | 13549 | -33% | -61% | 13167 | -36% | -65% | 17% of 13636 | +103% |
| yes | 4202 | 4198 | -10% | -2% | 4179 | -23% | -9% | 4115 | -27% | -18% | 23% of 4201 | +21860% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13079 | 13043 | -17% | -49% | 12967 | -31% | -59% | 12618 | -34% | -63% | 17% of 13054 | +103% |
| yes | 4759 | 4757 | -17% | -7% | 4735 | -29% | -30% | 4638 | -34% | -44% | 22% of 4757 | +19306% |
