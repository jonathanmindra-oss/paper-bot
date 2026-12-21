# Coin tracker

Updated 2026-12-21 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14782 (each once, at first sight)
- Scam filter: 10389 pass, 4393 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4139 | 4136 | -16% | -4% | 4125 | -28% | -18% | 4043 | -32% | -30% | 20% of 4136 | +22147% |
| soltracker | 9660 | 9640 | -18% | -51% | 9570 | -30% | -60% | 9175 | -32% | -64% | 16% of 9647 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14782 | 14755 | -17% | -39% | 14675 | -29% | -56% | 14204 | -32% | -61% | 18% of 14766 | +6298% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4393 | 4386 | -11% | -31% | 4354 | -37% | -60% | 4189 | -38% | -65% | 23% of 4390 | +21019% |
| pass | 10389 | 10369 | -19% | -41% | 10321 | -26% | -55% | 10015 | -30% | -60% | 16% of 10376 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11007 | 10985 | -19% | -51% | 10912 | -32% | -61% | 10491 | -34% | -65% | 17% of 10993 | +104% |
| yes | 3775 | 3770 | -10% | -1% | 3763 | -22% | -7% | 3713 | -27% | -14% | 23% of 3773 | +24266% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10617 | 10593 | -17% | -48% | 10524 | -30% | -59% | 10135 | -32% | -63% | 18% of 10604 | +104% |
| yes | 4139 | 4136 | -16% | -4% | 4125 | -28% | -18% | 4043 | -32% | -30% | 20% of 4136 | +22147% |
