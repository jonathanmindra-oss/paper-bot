# Coin tracker

Updated 2026-12-27 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18470 (each once, at first sight)
- Scam filter: 12721 pass, 5749 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4875 | 4874 | -18% | -8% | 4855 | -30% | -33% | 4760 | -34% | -47% | 22% of 4874 | +18830% |
| soltracker | 12660 | 12636 | -19% | -51% | 12563 | -33% | -60% | 12166 | -35% | -64% | 16% of 12643 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18470 | 18442 | -18% | -43% | 18353 | -31% | -57% | 17869 | -34% | -62% | 18% of 18453 | +5055% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5749 | 5740 | -14% | -39% | 5706 | -40% | -61% | 5548 | -41% | -65% | 23% of 5744 | +16064% |
| pass | 12721 | 12702 | -20% | -44% | 12647 | -28% | -56% | 12321 | -32% | -61% | 16% of 12709 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14202 | 14177 | -20% | -51% | 14098 | -34% | -61% | 13670 | -37% | -65% | 17% of 14185 | +102% |
| yes | 4268 | 4265 | -11% | -2% | 4255 | -23% | -10% | 4199 | -27% | -19% | 24% of 4268 | +21471% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13569 | 13542 | -18% | -49% | 13472 | -32% | -59% | 13083 | -35% | -63% | 17% of 13553 | +102% |
| yes | 4875 | 4874 | -18% | -8% | 4855 | -30% | -33% | 4760 | -34% | -47% | 22% of 4874 | +18830% |
