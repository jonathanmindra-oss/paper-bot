# Coin tracker

Updated 2026-12-26 22:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18220 (each once, at first sight)
- Scam filter: 12550 pass, 5670 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4820 | 4812 | -17% | -7% | 4783 | -30% | -31% | 4706 | -34% | -46% | 22% of 4812 | +19113% |
| soltracker | 12460 | 12429 | -19% | -51% | 12291 | -32% | -60% | 11972 | -35% | -64% | 16% of 12436 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18220 | 18177 | -18% | -43% | 18014 | -31% | -57% | 17626 | -34% | -62% | 18% of 18188 | +5149% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5670 | 5657 | -13% | -39% | 5588 | -39% | -61% | 5464 | -41% | -65% | 23% of 5661 | +16401% |
| pass | 12550 | 12520 | -19% | -44% | 12426 | -27% | -56% | 12162 | -31% | -61% | 16% of 12527 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13983 | 13948 | -20% | -51% | 13800 | -33% | -61% | 13467 | -37% | -65% | 17% of 13956 | +102% |
| yes | 4237 | 4229 | -11% | -2% | 4214 | -23% | -9% | 4159 | -27% | -19% | 23% of 4232 | +21679% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13374 | 13339 | -18% | -49% | 13205 | -32% | -59% | 12894 | -35% | -63% | 17% of 13350 | +102% |
| yes | 4820 | 4812 | -17% | -7% | 4783 | -30% | -31% | 4706 | -34% | -46% | 22% of 4812 | +19113% |
