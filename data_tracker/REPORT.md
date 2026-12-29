# Coin tracker

Updated 2026-12-29 23:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20095 (each once, at first sight)
- Scam filter: 13720 pass, 6375 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5203 | 5196 | -18% | -10% | 5155 | -31% | -37% | 5074 | -35% | -55% | 23% of 5196 | +18473% |
| soltracker | 13979 | 13941 | -19% | -51% | 13812 | -33% | -60% | 13466 | -37% | -64% | 16% of 13948 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20095 | 20046 | -18% | -44% | 19878 | -32% | -58% | 19453 | -36% | -63% | 18% of 20057 | +4864% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6375 | 6359 | -14% | -40% | 6294 | -40% | -61% | 6128 | -43% | -65% | 23% of 6363 | +14572% |
| pass | 13720 | 13687 | -20% | -44% | 13584 | -28% | -56% | 13325 | -32% | -61% | 16% of 13694 | +365% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15595 | 15553 | -20% | -51% | 15418 | -34% | -61% | 15056 | -38% | -65% | 17% of 15561 | +99% |
| yes | 4500 | 4493 | -11% | -2% | 4460 | -24% | -11% | 4397 | -27% | -20% | 24% of 4496 | +21337% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14866 | 14824 | -18% | -49% | 14697 | -32% | -59% | 14353 | -36% | -63% | 17% of 14835 | +100% |
| yes | 5203 | 5196 | -18% | -10% | 5155 | -31% | -37% | 5074 | -35% | -55% | 23% of 5196 | +18473% |
