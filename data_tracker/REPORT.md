# Coin tracker

Updated 2026-12-29 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19998 (each once, at first sight)
- Scam filter: 13653 pass, 6345 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5182 | 5172 | -18% | -10% | 5139 | -31% | -37% | 5051 | -35% | -54% | 22% of 5172 | +18530% |
| soltracker | 13903 | 13867 | -19% | -51% | 13725 | -33% | -60% | 13397 | -36% | -64% | 16% of 13874 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19998 | 19949 | -18% | -44% | 19777 | -32% | -58% | 19364 | -35% | -63% | 18% of 19960 | +4888% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6345 | 6325 | -14% | -40% | 6251 | -40% | -61% | 6106 | -43% | -65% | 23% of 6329 | +14671% |
| pass | 13653 | 13624 | -20% | -44% | 13526 | -28% | -56% | 13258 | -32% | -61% | 16% of 13631 | +366% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15515 | 15476 | -20% | -51% | 15332 | -34% | -61% | 14981 | -38% | -65% | 17% of 15484 | +100% |
| yes | 4483 | 4473 | -11% | -2% | 4445 | -24% | -11% | 4383 | -27% | -20% | 24% of 4476 | +21408% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14790 | 14751 | -18% | -49% | 14612 | -32% | -59% | 14287 | -36% | -63% | 17% of 14762 | +100% |
| yes | 5182 | 5172 | -18% | -10% | 5139 | -31% | -37% | 5051 | -35% | -54% | 22% of 5172 | +18530% |
