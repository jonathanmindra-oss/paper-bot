# Coin tracker

Updated 2026-12-24 08:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16692 (each once, at first sight)
- Scam filter: 11599 pass, 5093 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4524 | 4521 | -17% | -6% | 4504 | -29% | -25% | 4391 | -33% | -40% | 21% of 4521 | +20292% |
| soltracker | 11209 | 11185 | -18% | -51% | 11085 | -31% | -60% | 10637 | -34% | -64% | 16% of 11192 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16692 | 16661 | -17% | -42% | 16545 | -30% | -57% | 15987 | -33% | -62% | 18% of 16672 | +5599% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5093 | 5083 | -13% | -37% | 5031 | -38% | -60% | 4810 | -39% | -65% | 23% of 5087 | +18206% |
| pass | 11599 | 11578 | -19% | -43% | 11514 | -26% | -56% | 11177 | -30% | -61% | 16% of 11585 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12655 | 12629 | -19% | -51% | 12523 | -32% | -61% | 12043 | -35% | -65% | 17% of 12637 | +105% |
| yes | 4037 | 4032 | -10% | -1% | 4022 | -23% | -8% | 3944 | -26% | -17% | 23% of 4035 | +22710% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12142 | 12114 | -17% | -49% | 12015 | -30% | -59% | 11570 | -33% | -63% | 17% of 12125 | +105% |
| yes | 4524 | 4521 | -17% | -6% | 4504 | -29% | -25% | 4391 | -33% | -40% | 21% of 4521 | +20292% |
