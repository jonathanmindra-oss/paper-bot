# Coin tracker

Updated 2026-12-26 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17877 (each once, at first sight)
- Scam filter: 12326 pass, 5551 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4760 | 4758 | -17% | -7% | 4737 | -30% | -30% | 4638 | -34% | -44% | 22% of 4758 | +19298% |
| soltracker | 12170 | 12139 | -18% | -51% | 12053 | -32% | -60% | 11692 | -35% | -64% | 16% of 12146 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17877 | 17841 | -17% | -43% | 17736 | -31% | -57% | 17282 | -34% | -62% | 18% of 17852 | +5229% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5551 | 5538 | -13% | -38% | 5496 | -39% | -61% | 5335 | -40% | -65% | 23% of 5542 | +16674% |
| pass | 12326 | 12303 | -19% | -44% | 12240 | -27% | -56% | 11947 | -31% | -61% | 16% of 12310 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13675 | 13643 | -19% | -51% | 13554 | -33% | -61% | 13167 | -36% | -65% | 17% of 13651 | +103% |
| yes | 4202 | 4198 | -10% | -2% | 4182 | -23% | -9% | 4115 | -27% | -18% | 23% of 4201 | +21844% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13091 | 13057 | -17% | -49% | 12973 | -31% | -59% | 12618 | -34% | -63% | 17% of 13068 | +103% |
| yes | 4760 | 4758 | -17% | -7% | 4737 | -30% | -30% | 4638 | -34% | -44% | 22% of 4758 | +19298% |
