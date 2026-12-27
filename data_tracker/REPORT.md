# Coin tracker

Updated 2026-12-27 12:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18522 (each once, at first sight)
- Scam filter: 12750 pass, 5772 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4882 | 4879 | -18% | -8% | 4869 | -30% | -33% | 4768 | -34% | -47% | 22% of 4879 | +18776% |
| soltracker | 12705 | 12672 | -19% | -51% | 12605 | -32% | -60% | 12214 | -35% | -64% | 16% of 12679 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18522 | 18482 | -18% | -43% | 18406 | -31% | -57% | 17924 | -35% | -62% | 18% of 18493 | +5041% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5772 | 5755 | -14% | -39% | 5724 | -40% | -61% | 5563 | -41% | -65% | 23% of 5759 | +16013% |
| pass | 12750 | 12727 | -20% | -44% | 12682 | -28% | -56% | 12361 | -32% | -61% | 16% of 12734 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14247 | 14213 | -20% | -51% | 14144 | -34% | -61% | 13720 | -37% | -65% | 17% of 14221 | +102% |
| yes | 4275 | 4269 | -11% | -2% | 4262 | -23% | -10% | 4204 | -27% | -19% | 24% of 4272 | +21436% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13614 | 13577 | -18% | -49% | 13511 | -32% | -59% | 13130 | -35% | -63% | 17% of 13588 | +102% |
| yes | 4882 | 4879 | -18% | -8% | 4869 | -30% | -33% | 4768 | -34% | -47% | 22% of 4879 | +18776% |
