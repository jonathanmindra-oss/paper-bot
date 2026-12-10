# Coin tracker

Updated 2026-12-10 20:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8520 (each once, at first sight)
- Scam filter: 6263 pass, 2257 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2893 | 2881 | -13% | -1% | 2837 | -20% | -6% | 2753 | -24% | -11% | 15% of 2881 | +32165% |
| soltracker | 4578 | 4544 | -17% | -49% | 4421 | -29% | -59% | 4081 | -32% | -64% | 15% of 4547 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8520 | 8470 | -15% | -23% | 8306 | -26% | -49% | 7888 | -29% | -55% | 18% of 8477 | +11048% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2257 | 2243 | -7% | -5% | 2205 | -33% | -41% | 2108 | -33% | -54% | 22% of 2244 | +41392% |
| pass | 6263 | 6227 | -18% | -30% | 6101 | -23% | -50% | 5780 | -28% | -56% | 16% of 6233 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5613 | 5575 | -18% | -48% | 5442 | -30% | -60% | 5072 | -33% | -64% | 17% of 5579 | +100% |
| yes | 2907 | 2895 | -8% | -1% | 2864 | -17% | -3% | 2816 | -22% | -8% | 19% of 2898 | +31858% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5601 | 5563 | -15% | -42% | 5443 | -28% | -56% | 5109 | -32% | -61% | 19% of 5570 | +98% |
| yes | 2893 | 2881 | -13% | -1% | 2837 | -20% | -6% | 2753 | -24% | -11% | 15% of 2881 | +32165% |
