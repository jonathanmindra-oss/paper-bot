# Coin tracker

Updated 2026-12-29 23:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20084 (each once, at first sight)
- Scam filter: 13712 pass, 6372 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5203 | 5195 | -18% | -10% | 5155 | -31% | -37% | 5073 | -35% | -55% | 23% of 5195 | +18473% |
| soltracker | 13968 | 13941 | -19% | -51% | 13803 | -33% | -60% | 13459 | -37% | -64% | 16% of 13948 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20084 | 20045 | -18% | -44% | 19869 | -32% | -58% | 19446 | -36% | -63% | 18% of 20056 | +4866% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6372 | 6359 | -14% | -40% | 6289 | -40% | -61% | 6125 | -43% | -65% | 23% of 6363 | +14583% |
| pass | 13712 | 13686 | -20% | -44% | 13580 | -28% | -56% | 13321 | -32% | -61% | 16% of 13693 | +365% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15584 | 15553 | -20% | -51% | 15410 | -34% | -61% | 15050 | -38% | -65% | 17% of 15561 | +100% |
| yes | 4500 | 4492 | -11% | -2% | 4459 | -24% | -11% | 4396 | -27% | -20% | 24% of 4495 | +21342% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14855 | 14824 | -18% | -49% | 14688 | -32% | -59% | 14347 | -36% | -63% | 17% of 14835 | +100% |
| yes | 5203 | 5195 | -18% | -10% | 5155 | -31% | -37% | 5073 | -35% | -55% | 23% of 5195 | +18473% |
