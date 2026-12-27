# Coin tracker

Updated 2026-12-27 14:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18566 (each once, at first sight)
- Scam filter: 12781 pass, 5785 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4887 | 4883 | -18% | -8% | 4874 | -30% | -33% | 4775 | -34% | -48% | 22% of 4883 | +18757% |
| soltracker | 12744 | 12714 | -19% | -51% | 12631 | -33% | -60% | 12246 | -35% | -64% | 16% of 12721 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18566 | 18528 | -18% | -43% | 18437 | -31% | -57% | 17961 | -35% | -63% | 18% of 18539 | +5033% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5785 | 5773 | -14% | -40% | 5738 | -40% | -61% | 5576 | -41% | -65% | 23% of 5777 | +15974% |
| pass | 12781 | 12755 | -20% | -44% | 12699 | -28% | -56% | 12385 | -32% | -61% | 16% of 12762 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14288 | 14256 | -20% | -51% | 14172 | -34% | -61% | 13753 | -37% | -65% | 17% of 14264 | +102% |
| yes | 4278 | 4272 | -11% | -2% | 4265 | -23% | -10% | 4208 | -27% | -19% | 24% of 4275 | +21421% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13653 | 13619 | -18% | -49% | 13537 | -32% | -59% | 13160 | -35% | -63% | 17% of 13630 | +102% |
| yes | 4887 | 4883 | -18% | -8% | 4874 | -30% | -33% | 4775 | -34% | -48% | 22% of 4883 | +18757% |
