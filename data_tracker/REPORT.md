# Coin tracker

Updated 2026-12-27 15:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18574 (each once, at first sight)
- Scam filter: 12786 pass, 5788 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4890 | 4887 | -18% | -8% | 4874 | -30% | -33% | 4776 | -34% | -48% | 22% of 4887 | +18757% |
| soltracker | 12749 | 12737 | -19% | -51% | 12651 | -32% | -60% | 12268 | -35% | -64% | 16% of 12744 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18574 | 18555 | -18% | -43% | 18457 | -31% | -57% | 17984 | -35% | -62% | 18% of 18566 | +5027% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5788 | 5781 | -14% | -40% | 5743 | -40% | -61% | 5583 | -41% | -65% | 23% of 5785 | +15961% |
| pass | 12786 | 12774 | -20% | -44% | 12714 | -28% | -56% | 12401 | -32% | -61% | 16% of 12781 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14294 | 14280 | -20% | -51% | 14192 | -34% | -61% | 13775 | -37% | -65% | 17% of 14288 | +102% |
| yes | 4280 | 4275 | -11% | -2% | 4265 | -23% | -10% | 4209 | -27% | -19% | 24% of 4278 | +21421% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13658 | 13642 | -18% | -49% | 13557 | -32% | -59% | 13182 | -35% | -63% | 17% of 13653 | +102% |
| yes | 4890 | 4887 | -18% | -8% | 4874 | -30% | -33% | 4776 | -34% | -48% | 22% of 4887 | +18757% |
