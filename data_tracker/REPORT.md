# Coin tracker

Updated 2026-12-21 15:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14862 (each once, at first sight)
- Scam filter: 10443 pass, 4419 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4150 | 4148 | -17% | -4% | 4133 | -28% | -18% | 4053 | -32% | -30% | 20% of 4148 | +22104% |
| soltracker | 9732 | 9700 | -18% | -51% | 9619 | -30% | -60% | 9237 | -32% | -64% | 16% of 9707 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14862 | 14826 | -17% | -39% | 14731 | -29% | -56% | 14276 | -32% | -61% | 18% of 14837 | +6275% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4419 | 4409 | -11% | -31% | 4377 | -37% | -60% | 4211 | -38% | -65% | 23% of 4413 | +20909% |
| pass | 10443 | 10417 | -19% | -41% | 10354 | -26% | -55% | 10065 | -30% | -60% | 16% of 10424 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11082 | 11049 | -19% | -51% | 10962 | -31% | -61% | 10557 | -34% | -65% | 17% of 11057 | +104% |
| yes | 3780 | 3777 | -10% | -1% | 3769 | -22% | -7% | 3719 | -27% | -14% | 23% of 3780 | +24227% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10686 | 10652 | -17% | -48% | 10572 | -29% | -59% | 10197 | -32% | -63% | 18% of 10663 | +104% |
| yes | 4150 | 4148 | -17% | -4% | 4133 | -28% | -18% | 4053 | -32% | -30% | 20% of 4148 | +22104% |
