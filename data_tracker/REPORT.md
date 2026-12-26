# Coin tracker

Updated 2026-12-26 06:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17816 (each once, at first sight)
- Scam filter: 12291 pass, 5525 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4754 | 4750 | -17% | -7% | 4724 | -30% | -30% | 4633 | -34% | -44% | 21% of 4750 | +19350% |
| soltracker | 12113 | 12087 | -18% | -51% | 12015 | -32% | -60% | 11650 | -34% | -64% | 16% of 12094 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17816 | 17782 | -17% | -43% | 17685 | -31% | -57% | 17235 | -34% | -62% | 18% of 17793 | +5243% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5525 | 5514 | -13% | -38% | 5477 | -39% | -61% | 5318 | -40% | -65% | 23% of 5518 | +16731% |
| pass | 12291 | 12268 | -19% | -44% | 12208 | -27% | -56% | 11917 | -31% | -61% | 16% of 12275 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13617 | 13590 | -19% | -51% | 13511 | -33% | -61% | 13124 | -36% | -65% | 17% of 13598 | +103% |
| yes | 4199 | 4192 | -10% | -2% | 4174 | -23% | -9% | 4111 | -27% | -18% | 23% of 4195 | +21886% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13036 | 13006 | -17% | -49% | 12935 | -31% | -59% | 12576 | -34% | -63% | 17% of 13017 | +103% |
| yes | 4754 | 4750 | -17% | -7% | 4724 | -30% | -30% | 4633 | -34% | -44% | 21% of 4750 | +19350% |
