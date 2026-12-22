# Coin tracker

Updated 2026-12-22 20:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15680 (each once, at first sight)
- Scam filter: 10979 pass, 4701 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4315 | 4302 | -17% | -5% | 4273 | -28% | -21% | 4185 | -32% | -35% | 20% of 4302 | +21382% |
| soltracker | 10398 | 10366 | -18% | -51% | 10224 | -30% | -60% | 9854 | -33% | -64% | 15% of 10373 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15680 | 15632 | -17% | -41% | 15462 | -29% | -56% | 15013 | -32% | -62% | 18% of 15643 | +5984% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4701 | 4683 | -12% | -35% | 4621 | -37% | -60% | 4467 | -39% | -65% | 23% of 4687 | +19812% |
| pass | 10979 | 10949 | -19% | -42% | 10841 | -25% | -55% | 10546 | -30% | -60% | 16% of 10956 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11787 | 11754 | -19% | -51% | 11603 | -31% | -61% | 11214 | -35% | -65% | 17% of 11762 | +106% |
| yes | 3893 | 3878 | -10% | -1% | 3859 | -22% | -7% | 3799 | -26% | -15% | 23% of 3881 | +23664% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11339 | 11304 | -17% | -48% | 11163 | -29% | -59% | 10802 | -33% | -63% | 17% of 11315 | +105% |
| yes | 4315 | 4302 | -17% | -5% | 4273 | -28% | -21% | 4185 | -32% | -35% | 20% of 4302 | +21382% |
