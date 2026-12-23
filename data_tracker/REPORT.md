# Coin tracker

Updated 2026-12-23 13:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16093 (each once, at first sight)
- Scam filter: 11246 pass, 4847 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4408 | 4404 | -17% | -5% | 4384 | -29% | -24% | 4268 | -32% | -36% | 21% of 4404 | +20844% |
| soltracker | 10722 | 10706 | -18% | -51% | 10617 | -30% | -60% | 10190 | -33% | -64% | 16% of 10713 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16093 | 16069 | -17% | -41% | 15960 | -29% | -57% | 15424 | -33% | -62% | 18% of 16080 | +5800% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4847 | 4840 | -12% | -35% | 4800 | -38% | -60% | 4605 | -39% | -65% | 23% of 4844 | +19077% |
| pass | 11246 | 11229 | -19% | -42% | 11160 | -26% | -55% | 10819 | -30% | -61% | 16% of 11236 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12138 | 12118 | -19% | -51% | 12020 | -32% | -61% | 11568 | -35% | -65% | 17% of 12126 | +105% |
| yes | 3955 | 3951 | -10% | -1% | 3940 | -23% | -8% | 3856 | -26% | -15% | 23% of 3954 | +23180% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11659 | 11639 | -17% | -48% | 11550 | -30% | -59% | 11130 | -33% | -63% | 17% of 11650 | +105% |
| yes | 4408 | 4404 | -17% | -5% | 4384 | -29% | -24% | 4268 | -32% | -36% | 21% of 4404 | +20844% |
