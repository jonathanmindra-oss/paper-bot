# Coin tracker

Updated 2026-12-23 07:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15980 (each once, at first sight)
- Scam filter: 11170 pass, 4810 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4386 | 4384 | -17% | -5% | 4362 | -29% | -24% | 4252 | -32% | -36% | 21% of 4384 | +20948% |
| soltracker | 10631 | 10605 | -18% | -51% | 10505 | -30% | -60% | 10092 | -34% | -64% | 16% of 10612 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15980 | 15948 | -17% | -41% | 15827 | -29% | -57% | 15312 | -33% | -62% | 18% of 15959 | +5848% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4810 | 4798 | -13% | -36% | 4759 | -38% | -60% | 4572 | -39% | -65% | 23% of 4802 | +19240% |
| pass | 11170 | 11150 | -19% | -42% | 11068 | -26% | -55% | 10740 | -30% | -61% | 16% of 11157 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12036 | 12008 | -19% | -51% | 11901 | -32% | -61% | 11466 | -35% | -65% | 17% of 12016 | +105% |
| yes | 3944 | 3940 | -10% | -1% | 3926 | -22% | -8% | 3846 | -26% | -15% | 23% of 3943 | +23262% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11568 | 11538 | -17% | -48% | 11439 | -30% | -59% | 11034 | -33% | -63% | 17% of 11549 | +105% |
| yes | 4386 | 4384 | -17% | -5% | 4362 | -29% | -24% | 4252 | -32% | -36% | 21% of 4384 | +20948% |
