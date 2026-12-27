# Coin tracker

Updated 2026-12-27 18:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18682 (each once, at first sight)
- Scam filter: 12849 pass, 5833 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4914 | 4909 | -18% | -8% | 4883 | -30% | -33% | 4796 | -34% | -48% | 22% of 4909 | +18722% |
| soltracker | 12835 | 12799 | -19% | -51% | 12708 | -33% | -60% | 12375 | -36% | -64% | 16% of 12806 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18682 | 18638 | -18% | -43% | 18522 | -31% | -57% | 18109 | -35% | -63% | 18% of 18649 | +5010% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5833 | 5813 | -14% | -39% | 5772 | -40% | -61% | 5633 | -42% | -65% | 23% of 5817 | +15881% |
| pass | 12849 | 12825 | -20% | -44% | 12750 | -28% | -56% | 12476 | -32% | -61% | 16% of 12832 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14389 | 14351 | -20% | -51% | 14250 | -34% | -61% | 13887 | -37% | -65% | 17% of 14359 | +102% |
| yes | 4293 | 4287 | -10% | -2% | 4272 | -23% | -10% | 4222 | -27% | -19% | 24% of 4290 | +21385% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13742 | 13703 | -18% | -49% | 13613 | -32% | -59% | 13287 | -35% | -63% | 17% of 13714 | +102% |
| yes | 4914 | 4909 | -18% | -8% | 4883 | -30% | -33% | 4796 | -34% | -48% | 22% of 4909 | +18722% |
