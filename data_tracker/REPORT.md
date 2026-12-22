# Coin tracker

Updated 2026-12-22 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15721 (each once, at first sight)
- Scam filter: 11000 pass, 4721 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4329 | 4315 | -17% | -5% | 4282 | -28% | -21% | 4192 | -32% | -35% | 20% of 4315 | +21338% |
| soltracker | 10426 | 10391 | -18% | -51% | 10260 | -30% | -60% | 9891 | -33% | -64% | 16% of 10398 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15721 | 15669 | -17% | -41% | 15507 | -29% | -56% | 15057 | -33% | -62% | 18% of 15680 | +5967% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4721 | 4697 | -12% | -35% | 4636 | -37% | -60% | 4483 | -39% | -65% | 23% of 4701 | +19748% |
| pass | 11000 | 10972 | -19% | -42% | 10871 | -25% | -55% | 10574 | -30% | -60% | 16% of 10979 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11817 | 11779 | -19% | -51% | 11642 | -31% | -61% | 11255 | -35% | -65% | 17% of 11787 | +106% |
| yes | 3904 | 3890 | -10% | -1% | 3865 | -22% | -7% | 3802 | -26% | -15% | 23% of 3893 | +23628% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11366 | 11328 | -17% | -48% | 11199 | -29% | -59% | 10839 | -33% | -63% | 17% of 11339 | +106% |
| yes | 4329 | 4315 | -17% | -5% | 4282 | -28% | -21% | 4192 | -32% | -35% | 20% of 4315 | +21338% |
