# Coin tracker

Updated 2026-12-27 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18542 (each once, at first sight)
- Scam filter: 12765 pass, 5777 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4886 | 4882 | -18% | -8% | 4873 | -30% | -33% | 4771 | -34% | -48% | 22% of 4882 | +18761% |
| soltracker | 12721 | 12698 | -19% | -51% | 12625 | -32% | -60% | 12231 | -35% | -64% | 16% of 12705 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18542 | 18511 | -18% | -43% | 18430 | -31% | -57% | 17943 | -35% | -62% | 18% of 18522 | +5034% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5777 | 5768 | -14% | -40% | 5731 | -40% | -61% | 5572 | -41% | -65% | 23% of 5772 | +15994% |
| pass | 12765 | 12743 | -20% | -44% | 12699 | -28% | -56% | 12371 | -32% | -61% | 16% of 12750 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14265 | 14239 | -20% | -51% | 14166 | -34% | -61% | 13737 | -37% | -65% | 17% of 14247 | +102% |
| yes | 4277 | 4272 | -11% | -2% | 4264 | -23% | -10% | 4206 | -27% | -19% | 24% of 4275 | +21426% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13630 | 13603 | -18% | -49% | 13531 | -32% | -59% | 13146 | -35% | -63% | 17% of 13614 | +102% |
| yes | 4886 | 4882 | -18% | -8% | 4873 | -30% | -33% | 4771 | -34% | -48% | 22% of 4882 | +18761% |
