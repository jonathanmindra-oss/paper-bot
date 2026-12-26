# Coin tracker

Updated 2026-12-26 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17940 (each once, at first sight)
- Scam filter: 12372 pass, 5568 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4770 | 4766 | -17% | -7% | 4753 | -30% | -31% | 4652 | -34% | -44% | 22% of 4766 | +19233% |
| soltracker | 12224 | 12201 | -18% | -51% | 12108 | -32% | -60% | 11763 | -35% | -64% | 16% of 12208 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17940 | 17910 | -17% | -43% | 17806 | -31% | -57% | 17367 | -34% | -62% | 18% of 17921 | +5208% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5568 | 5558 | -13% | -38% | 5521 | -39% | -61% | 5360 | -40% | -65% | 23% of 5562 | +16599% |
| pass | 12372 | 12352 | -19% | -44% | 12285 | -27% | -56% | 12007 | -31% | -61% | 16% of 12359 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13731 | 13706 | -20% | -51% | 13611 | -33% | -61% | 13244 | -36% | -65% | 17% of 13714 | +103% |
| yes | 4209 | 4204 | -10% | -2% | 4195 | -23% | -9% | 4123 | -27% | -18% | 23% of 4207 | +21777% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13144 | 13118 | -17% | -49% | 13027 | -31% | -59% | 12689 | -34% | -63% | 17% of 13129 | +103% |
| yes | 4770 | 4766 | -17% | -7% | 4753 | -30% | -31% | 4652 | -34% | -44% | 22% of 4766 | +19233% |
