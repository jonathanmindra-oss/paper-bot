# Coin tracker

Updated 2026-12-23 06:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15949 (each once, at first sight)
- Scam filter: 11147 pass, 4802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4382 | 4380 | -17% | -5% | 4352 | -29% | -23% | 4244 | -32% | -36% | 21% of 4380 | +20996% |
| soltracker | 10604 | 10581 | -18% | -51% | 10459 | -30% | -60% | 10062 | -33% | -64% | 16% of 10588 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15949 | 15921 | -17% | -41% | 15772 | -29% | -57% | 15275 | -33% | -62% | 18% of 15932 | +5868% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4802 | 4795 | -13% | -36% | 4737 | -38% | -60% | 4557 | -39% | -65% | 23% of 4799 | +19329% |
| pass | 11147 | 11126 | -19% | -42% | 11035 | -26% | -55% | 10718 | -30% | -61% | 16% of 11133 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12007 | 11982 | -19% | -51% | 11853 | -31% | -61% | 11437 | -35% | -65% | 17% of 11990 | +105% |
| yes | 3942 | 3939 | -10% | -1% | 3919 | -22% | -8% | 3838 | -26% | -15% | 23% of 3942 | +23304% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11541 | 11515 | -17% | -48% | 11394 | -29% | -59% | 11005 | -33% | -63% | 17% of 11526 | +105% |
| yes | 4382 | 4380 | -17% | -5% | 4352 | -29% | -23% | 4244 | -32% | -36% | 21% of 4380 | +20996% |
