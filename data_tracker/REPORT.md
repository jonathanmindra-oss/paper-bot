# Coin tracker

Updated 2026-12-26 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18188 (each once, at first sight)
- Scam filter: 12527 pass, 5661 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4812 | 4804 | -17% | -7% | 4777 | -30% | -31% | 4698 | -34% | -46% | 22% of 4804 | +19137% |
| soltracker | 12436 | 12412 | -19% | -51% | 12267 | -32% | -60% | 11945 | -35% | -64% | 16% of 12419 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18188 | 18152 | -18% | -43% | 17984 | -31% | -57% | 17592 | -34% | -62% | 18% of 18163 | +5157% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5661 | 5647 | -13% | -39% | 5582 | -39% | -61% | 5453 | -41% | -65% | 23% of 5651 | +16418% |
| pass | 12527 | 12505 | -19% | -44% | 12402 | -27% | -56% | 12139 | -31% | -61% | 16% of 12512 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13956 | 13926 | -20% | -51% | 13774 | -33% | -61% | 13439 | -37% | -65% | 17% of 13934 | +102% |
| yes | 4232 | 4226 | -10% | -2% | 4210 | -23% | -9% | 4153 | -27% | -18% | 23% of 4229 | +21700% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13350 | 13322 | -18% | -49% | 13181 | -31% | -59% | 12868 | -34% | -63% | 17% of 13333 | +102% |
| yes | 4812 | 4804 | -17% | -7% | 4777 | -30% | -31% | 4698 | -34% | -46% | 22% of 4804 | +19137% |
