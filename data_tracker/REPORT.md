# Coin tracker

Updated 2026-12-23 05:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15940 (each once, at first sight)
- Scam filter: 11140 pass, 4800 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4381 | 4379 | -17% | -5% | 4341 | -28% | -23% | 4238 | -32% | -36% | 21% of 4379 | +21049% |
| soltracker | 10596 | 10567 | -18% | -51% | 10443 | -30% | -60% | 10055 | -33% | -64% | 16% of 10574 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15940 | 15906 | -17% | -41% | 15745 | -29% | -57% | 15262 | -33% | -62% | 18% of 15917 | +5878% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4800 | 4790 | -13% | -36% | 4727 | -38% | -60% | 4555 | -39% | -65% | 23% of 4794 | +19370% |
| pass | 11140 | 11116 | -19% | -42% | 11018 | -26% | -55% | 10707 | -30% | -61% | 16% of 11123 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11998 | 11968 | -19% | -51% | 11836 | -31% | -61% | 11428 | -35% | -65% | 17% of 11976 | +105% |
| yes | 3942 | 3938 | -10% | -1% | 3909 | -22% | -7% | 3834 | -26% | -15% | 23% of 3941 | +23363% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11533 | 11501 | -17% | -48% | 11378 | -29% | -59% | 10998 | -33% | -63% | 17% of 11512 | +105% |
| yes | 4381 | 4379 | -17% | -5% | 4341 | -28% | -23% | 4238 | -32% | -36% | 21% of 4379 | +21049% |
