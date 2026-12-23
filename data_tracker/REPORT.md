# Coin tracker

Updated 2026-12-23 12:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16093 (each once, at first sight)
- Scam filter: 11246 pass, 4847 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4408 | 4404 | -17% | -5% | 4384 | -29% | -24% | 4267 | -32% | -36% | 21% of 4404 | +20844% |
| soltracker | 10722 | 10696 | -18% | -51% | 10607 | -30% | -60% | 10180 | -33% | -64% | 16% of 10703 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16093 | 16059 | -17% | -41% | 15950 | -29% | -57% | 15413 | -33% | -62% | 18% of 16070 | +5804% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4847 | 4835 | -13% | -35% | 4798 | -38% | -60% | 4601 | -39% | -65% | 23% of 4839 | +19085% |
| pass | 11246 | 11224 | -19% | -42% | 11152 | -26% | -55% | 10812 | -30% | -61% | 16% of 11231 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12138 | 12108 | -19% | -51% | 12010 | -32% | -61% | 11557 | -35% | -65% | 17% of 12116 | +105% |
| yes | 3955 | 3951 | -10% | -1% | 3940 | -23% | -8% | 3856 | -26% | -15% | 23% of 3954 | +23180% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11659 | 11629 | -17% | -48% | 11540 | -30% | -59% | 11120 | -33% | -63% | 17% of 11640 | +105% |
| yes | 4408 | 4404 | -17% | -5% | 4384 | -29% | -24% | 4267 | -32% | -36% | 21% of 4404 | +20844% |
