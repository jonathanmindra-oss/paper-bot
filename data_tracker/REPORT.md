# Coin tracker

Updated 2026-12-26 12:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17939 (each once, at first sight)
- Scam filter: 12371 pass, 5568 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4769 | 4766 | -17% | -7% | 4752 | -30% | -31% | 4652 | -34% | -44% | 22% of 4766 | +19237% |
| soltracker | 12224 | 12201 | -18% | -51% | 12108 | -32% | -60% | 11751 | -35% | -64% | 16% of 12208 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17939 | 17910 | -17% | -43% | 17805 | -31% | -57% | 17355 | -34% | -62% | 18% of 17921 | +5209% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5568 | 5558 | -13% | -38% | 5521 | -39% | -61% | 5356 | -40% | -65% | 23% of 5562 | +16599% |
| pass | 12371 | 12352 | -19% | -44% | 12284 | -27% | -56% | 11999 | -31% | -61% | 16% of 12359 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13731 | 13706 | -20% | -51% | 13611 | -33% | -61% | 13232 | -36% | -65% | 17% of 13714 | +103% |
| yes | 4208 | 4204 | -10% | -2% | 4194 | -23% | -9% | 4123 | -27% | -18% | 23% of 4207 | +21782% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13144 | 13118 | -17% | -49% | 13027 | -31% | -59% | 12677 | -34% | -63% | 17% of 13129 | +103% |
| yes | 4769 | 4766 | -17% | -7% | 4752 | -30% | -31% | 4652 | -34% | -44% | 22% of 4766 | +19237% |
