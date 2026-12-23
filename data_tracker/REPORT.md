# Coin tracker

Updated 2026-12-23 05:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15941 (each once, at first sight)
- Scam filter: 11141 pass, 4800 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4382 | 4379 | -17% | -5% | 4349 | -29% | -23% | 4241 | -32% | -36% | 21% of 4379 | +21010% |
| soltracker | 10596 | 10581 | -18% | -51% | 10459 | -30% | -60% | 10055 | -33% | -64% | 16% of 10588 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15941 | 15920 | -17% | -41% | 15769 | -29% | -57% | 15265 | -33% | -62% | 18% of 15931 | +5869% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4800 | 4795 | -13% | -36% | 4737 | -38% | -60% | 4555 | -39% | -65% | 23% of 4799 | +19329% |
| pass | 11141 | 11125 | -19% | -42% | 11032 | -26% | -55% | 10710 | -30% | -61% | 16% of 11132 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11999 | 11982 | -19% | -51% | 11852 | -31% | -61% | 11429 | -35% | -65% | 17% of 11990 | +105% |
| yes | 3942 | 3938 | -10% | -1% | 3917 | -22% | -8% | 3836 | -26% | -15% | 23% of 3941 | +23315% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11533 | 11515 | -17% | -48% | 11394 | -29% | -59% | 10998 | -33% | -63% | 17% of 11526 | +105% |
| yes | 4382 | 4379 | -17% | -5% | 4349 | -29% | -23% | 4241 | -32% | -36% | 21% of 4379 | +21010% |
