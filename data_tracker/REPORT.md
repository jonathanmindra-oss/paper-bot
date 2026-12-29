# Coin tracker

Updated 2026-12-29 08:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19658 (each once, at first sight)
- Scam filter: 13453 pass, 6205 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5113 | 5109 | -18% | -10% | 5087 | -31% | -37% | 4981 | -34% | -52% | 22% of 5109 | +18718% |
| soltracker | 13628 | 13607 | -19% | -51% | 13526 | -33% | -60% | 13102 | -36% | -64% | 16% of 13614 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19658 | 19629 | -18% | -44% | 19526 | -32% | -58% | 19006 | -35% | -63% | 18% of 19640 | +4950% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6205 | 6198 | -14% | -40% | 6153 | -40% | -61% | 5962 | -42% | -65% | 23% of 6202 | +14903% |
| pass | 13453 | 13431 | -20% | -44% | 13373 | -28% | -56% | 13044 | -32% | -62% | 16% of 13438 | +369% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15225 | 15202 | -20% | -51% | 15119 | -34% | -61% | 14665 | -38% | -65% | 17% of 15210 | +100% |
| yes | 4433 | 4427 | -11% | -2% | 4407 | -24% | -11% | 4341 | -27% | -20% | 24% of 4430 | +21592% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14519 | 14494 | -18% | -49% | 14413 | -32% | -59% | 13999 | -36% | -63% | 17% of 14505 | +100% |
| yes | 5113 | 5109 | -18% | -10% | 5087 | -31% | -37% | 4981 | -34% | -52% | 22% of 5109 | +18718% |
