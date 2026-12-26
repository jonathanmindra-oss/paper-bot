# Coin tracker

Updated 2026-12-26 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17993 (each once, at first sight)
- Scam filter: 12407 pass, 5586 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4777 | 4775 | -17% | -7% | 4760 | -30% | -31% | 4664 | -34% | -45% | 22% of 4775 | +19205% |
| soltracker | 12272 | 12252 | -19% | -51% | 12165 | -32% | -60% | 11799 | -35% | -64% | 16% of 12259 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17993 | 17967 | -17% | -43% | 17868 | -31% | -57% | 17415 | -34% | -62% | 18% of 17978 | +5191% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5586 | 5578 | -13% | -39% | 5547 | -39% | -61% | 5376 | -41% | -65% | 23% of 5582 | +16522% |
| pass | 12407 | 12389 | -19% | -44% | 12321 | -27% | -56% | 12039 | -31% | -61% | 16% of 12396 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13780 | 13759 | -20% | -51% | 13669 | -33% | -61% | 13284 | -36% | -65% | 17% of 13767 | +103% |
| yes | 4213 | 4208 | -11% | -2% | 4199 | -23% | -9% | 4131 | -27% | -18% | 23% of 4211 | +21756% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13190 | 13166 | -18% | -49% | 13082 | -31% | -59% | 12725 | -34% | -63% | 17% of 13177 | +103% |
| yes | 4777 | 4775 | -17% | -7% | 4760 | -30% | -31% | 4664 | -34% | -45% | 22% of 4775 | +19205% |
