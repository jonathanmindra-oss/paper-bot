# Coin tracker

Updated 2026-12-22 12:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15412 (each once, at first sight)
- Scam filter: 10812 pass, 4600 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4265 | 4260 | -17% | -5% | 4246 | -28% | -21% | 4138 | -31% | -33% | 20% of 4260 | +21518% |
| soltracker | 10177 | 10149 | -18% | -51% | 10061 | -31% | -60% | 9650 | -33% | -64% | 16% of 10156 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15412 | 15376 | -17% | -40% | 15276 | -29% | -56% | 14767 | -32% | -62% | 18% of 15387 | +6055% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4600 | 4591 | -12% | -32% | 4556 | -37% | -60% | 4387 | -38% | -65% | 23% of 4595 | +20093% |
| pass | 10812 | 10785 | -19% | -42% | 10720 | -26% | -55% | 10380 | -30% | -60% | 16% of 10792 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11555 | 11525 | -19% | -51% | 11436 | -32% | -61% | 10996 | -34% | -65% | 17% of 11533 | +104% |
| yes | 3857 | 3851 | -10% | -1% | 3840 | -22% | -7% | 3771 | -26% | -14% | 23% of 3854 | +23781% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11121 | 11090 | -17% | -48% | 11004 | -30% | -59% | 10603 | -33% | -63% | 18% of 11101 | +104% |
| yes | 4265 | 4260 | -17% | -5% | 4246 | -28% | -21% | 4138 | -31% | -33% | 20% of 4260 | +21518% |
