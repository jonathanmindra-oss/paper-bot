# Coin tracker

Updated 2026-12-22 14:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15457 (each once, at first sight)
- Scam filter: 10837 pass, 4620 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4272 | 4268 | -17% | -5% | 4254 | -28% | -21% | 4146 | -32% | -33% | 20% of 4268 | +21478% |
| soltracker | 10216 | 10187 | -18% | -51% | 10100 | -31% | -60% | 9691 | -33% | -64% | 16% of 10194 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15457 | 15421 | -17% | -40% | 15322 | -29% | -56% | 14815 | -32% | -62% | 18% of 15432 | +6037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4620 | 4604 | -12% | -33% | 4573 | -37% | -60% | 4405 | -38% | -65% | 23% of 4608 | +20018% |
| pass | 10837 | 10817 | -19% | -42% | 10749 | -26% | -55% | 10410 | -29% | -60% | 16% of 10824 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11595 | 11565 | -19% | -51% | 11475 | -32% | -61% | 11039 | -34% | -65% | 17% of 11573 | +104% |
| yes | 3862 | 3856 | -10% | -1% | 3847 | -22% | -7% | 3776 | -26% | -14% | 23% of 3859 | +23738% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11159 | 11127 | -17% | -48% | 11042 | -30% | -59% | 10643 | -32% | -63% | 17% of 11138 | +104% |
| yes | 4272 | 4268 | -17% | -5% | 4254 | -28% | -21% | 4146 | -32% | -33% | 20% of 4268 | +21478% |
