# Coin tracker

Updated 2026-12-29 21:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20036 (each once, at first sight)
- Scam filter: 13679 pass, 6357 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5191 | 5184 | -18% | -10% | 5144 | -31% | -37% | 5063 | -35% | -54% | 22% of 5184 | +18512% |
| soltracker | 13932 | 13896 | -19% | -51% | 13771 | -33% | -60% | 13422 | -37% | -64% | 16% of 13903 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20036 | 19989 | -18% | -44% | 19828 | -32% | -58% | 19400 | -36% | -63% | 18% of 20000 | +4876% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6357 | 6342 | -14% | -40% | 6278 | -40% | -61% | 6115 | -43% | -65% | 23% of 6346 | +14608% |
| pass | 13679 | 13647 | -20% | -44% | 13550 | -28% | -56% | 13285 | -32% | -61% | 16% of 13654 | +365% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15546 | 15507 | -20% | -51% | 15374 | -34% | -61% | 15011 | -38% | -65% | 17% of 15515 | +100% |
| yes | 4490 | 4482 | -11% | -2% | 4454 | -24% | -11% | 4389 | -27% | -20% | 24% of 4485 | +21365% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14819 | 14779 | -18% | -49% | 14658 | -32% | -59% | 14311 | -36% | -63% | 17% of 14790 | +100% |
| yes | 5191 | 5184 | -18% | -10% | 5144 | -31% | -37% | 5063 | -35% | -54% | 22% of 5184 | +18512% |
