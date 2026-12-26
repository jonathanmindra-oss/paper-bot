# Coin tracker

Updated 2026-12-26 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17768 (each once, at first sight)
- Scam filter: 12261 pass, 5507 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4744 | 4739 | -17% | -7% | 4709 | -29% | -30% | 4626 | -34% | -45% | 22% of 4739 | +19412% |
| soltracker | 12075 | 12051 | -18% | -51% | 11980 | -32% | -60% | 11618 | -34% | -64% | 16% of 12058 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17768 | 17736 | -17% | -43% | 17636 | -31% | -57% | 17196 | -34% | -62% | 18% of 17747 | +5258% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5507 | 5496 | -13% | -38% | 5466 | -39% | -60% | 5300 | -40% | -65% | 23% of 5500 | +16765% |
| pass | 12261 | 12240 | -19% | -44% | 12170 | -27% | -56% | 11896 | -31% | -61% | 16% of 12247 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13578 | 13553 | -19% | -51% | 13475 | -33% | -61% | 13092 | -36% | -65% | 17% of 13561 | +103% |
| yes | 4190 | 4183 | -11% | -2% | 4161 | -23% | -9% | 4104 | -27% | -18% | 23% of 4186 | +21954% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12998 | 12971 | -17% | -49% | 12901 | -31% | -59% | 12544 | -34% | -63% | 17% of 12982 | +103% |
| yes | 4744 | 4739 | -17% | -7% | 4709 | -29% | -30% | 4626 | -34% | -45% | 22% of 4739 | +19412% |
