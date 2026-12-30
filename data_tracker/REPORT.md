# Coin tracker

Updated 2026-12-30 04:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20210 (each once, at first sight)
- Scam filter: 13800 pass, 6410 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5238 | 5232 | -18% | -10% | 5197 | -31% | -38% | 5098 | -35% | -56% | 23% of 5232 | +18324% |
| soltracker | 14060 | 14038 | -19% | -51% | 13943 | -33% | -60% | 13561 | -37% | -64% | 16% of 14045 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20210 | 20178 | -18% | -44% | 20049 | -32% | -58% | 19572 | -36% | -63% | 18% of 20189 | +4823% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6410 | 6399 | -14% | -40% | 6359 | -40% | -61% | 6168 | -43% | -65% | 23% of 6403 | +14424% |
| pass | 13800 | 13779 | -20% | -44% | 13690 | -28% | -56% | 13404 | -32% | -61% | 16% of 13786 | +362% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15687 | 15661 | -21% | -51% | 15555 | -35% | -61% | 15155 | -38% | -65% | 17% of 15669 | +99% |
| yes | 4523 | 4517 | -11% | -2% | 4494 | -24% | -11% | 4417 | -27% | -20% | 24% of 4520 | +21176% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14946 | 14920 | -18% | -49% | 14826 | -32% | -59% | 14448 | -36% | -63% | 17% of 14931 | +100% |
| yes | 5238 | 5232 | -18% | -10% | 5197 | -31% | -38% | 5098 | -35% | -56% | 23% of 5232 | +18324% |
