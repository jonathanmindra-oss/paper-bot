# Coin tracker

Updated 2026-12-23 06:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15950 (each once, at first sight)
- Scam filter: 11148 pass, 4802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4383 | 4381 | -17% | -5% | 4354 | -29% | -23% | 4246 | -32% | -36% | 21% of 4381 | +20986% |
| soltracker | 10604 | 10589 | -18% | -51% | 10477 | -30% | -60% | 10062 | -33% | -64% | 16% of 10596 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15950 | 15929 | -17% | -41% | 15791 | -29% | -57% | 15277 | -33% | -62% | 18% of 15940 | +5861% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4802 | 4796 | -13% | -36% | 4748 | -38% | -60% | 4557 | -39% | -65% | 23% of 4800 | +19285% |
| pass | 11148 | 11133 | -19% | -42% | 11043 | -26% | -55% | 10720 | -30% | -61% | 16% of 11140 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12007 | 11990 | -19% | -51% | 11871 | -31% | -61% | 11437 | -35% | -65% | 17% of 11998 | +105% |
| yes | 3943 | 3939 | -10% | -1% | 3920 | -22% | -8% | 3840 | -26% | -15% | 23% of 3942 | +23298% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11541 | 11522 | -17% | -48% | 11411 | -29% | -59% | 11005 | -33% | -63% | 17% of 11533 | +105% |
| yes | 4383 | 4381 | -17% | -5% | 4354 | -29% | -23% | 4246 | -32% | -36% | 21% of 4381 | +20986% |
