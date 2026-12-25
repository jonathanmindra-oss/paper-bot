# Coin tracker

Updated 2026-12-25 18:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17537 (each once, at first sight)
- Scam filter: 12100 pass, 5437 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4682 | 4680 | -17% | -6% | 4652 | -29% | -29% | 4571 | -33% | -44% | 21% of 4680 | +19649% |
| soltracker | 11900 | 11865 | -18% | -51% | 11762 | -32% | -60% | 11402 | -34% | -64% | 16% of 11872 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17537 | 17496 | -17% | -43% | 17366 | -30% | -57% | 16926 | -34% | -62% | 18% of 17507 | +5338% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5437 | 5421 | -13% | -38% | 5359 | -39% | -60% | 5190 | -40% | -65% | 23% of 5425 | +17098% |
| pass | 12100 | 12075 | -19% | -44% | 12007 | -27% | -56% | 11736 | -31% | -61% | 16% of 12082 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13389 | 13353 | -19% | -51% | 13243 | -33% | -61% | 12860 | -36% | -65% | 17% of 13361 | +104% |
| yes | 4148 | 4143 | -10% | -2% | 4123 | -23% | -9% | 4066 | -27% | -17% | 23% of 4146 | +22155% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12829 | 12790 | -17% | -49% | 12688 | -31% | -59% | 12329 | -34% | -63% | 17% of 12801 | +104% |
| yes | 4682 | 4680 | -17% | -6% | 4652 | -29% | -29% | 4571 | -33% | -44% | 21% of 4680 | +19649% |
