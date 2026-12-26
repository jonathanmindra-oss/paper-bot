# Coin tracker

Updated 2026-12-26 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17908 (each once, at first sight)
- Scam filter: 12350 pass, 5558 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4764 | 4760 | -17% | -7% | 4745 | -30% | -31% | 4642 | -34% | -44% | 21% of 4760 | +19265% |
| soltracker | 12197 | 12173 | -18% | -51% | 12078 | -32% | -60% | 11722 | -35% | -64% | 16% of 12180 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17908 | 17876 | -17% | -43% | 17768 | -31% | -57% | 17316 | -34% | -62% | 18% of 17887 | +5219% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5558 | 5551 | -13% | -38% | 5506 | -39% | -61% | 5345 | -40% | -65% | 23% of 5555 | +16644% |
| pass | 12350 | 12325 | -19% | -44% | 12262 | -27% | -56% | 11971 | -31% | -61% | 16% of 12332 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13703 | 13677 | -19% | -51% | 13580 | -33% | -61% | 13199 | -36% | -65% | 17% of 13685 | +103% |
| yes | 4205 | 4199 | -10% | -2% | 4188 | -23% | -9% | 4117 | -27% | -18% | 23% of 4202 | +21813% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13118 | 13090 | -17% | -49% | 12997 | -31% | -59% | 12648 | -34% | -63% | 17% of 13101 | +103% |
| yes | 4764 | 4760 | -17% | -7% | 4745 | -30% | -31% | 4642 | -34% | -44% | 21% of 4760 | +19265% |
