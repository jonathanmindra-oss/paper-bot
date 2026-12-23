# Coin tracker

Updated 2026-12-23 06:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15959 (each once, at first sight)
- Scam filter: 11157 pass, 4802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4384 | 4382 | -17% | -5% | 4356 | -29% | -23% | 4250 | -32% | -36% | 21% of 4382 | +20977% |
| soltracker | 10612 | 10597 | -18% | -51% | 10492 | -30% | -60% | 10067 | -33% | -64% | 16% of 10604 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15959 | 15938 | -17% | -41% | 15808 | -29% | -57% | 15285 | -33% | -62% | 18% of 15949 | +5855% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4802 | 4798 | -13% | -36% | 4753 | -38% | -60% | 4562 | -39% | -65% | 23% of 4802 | +19264% |
| pass | 11157 | 11140 | -19% | -42% | 11055 | -26% | -55% | 10723 | -30% | -61% | 16% of 11147 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12016 | 11999 | -19% | -51% | 11886 | -32% | -61% | 11441 | -35% | -65% | 17% of 12007 | +105% |
| yes | 3943 | 3939 | -10% | -1% | 3922 | -22% | -8% | 3844 | -26% | -15% | 23% of 3942 | +23286% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11549 | 11530 | -17% | -48% | 11426 | -30% | -59% | 11009 | -33% | -63% | 17% of 11541 | +105% |
| yes | 4384 | 4382 | -17% | -5% | 4356 | -29% | -23% | 4250 | -32% | -36% | 21% of 4382 | +20977% |
