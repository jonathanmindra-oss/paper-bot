# Coin tracker

Updated 2026-12-27 15:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18584 (each once, at first sight)
- Scam filter: 12793 pass, 5791 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4893 | 4889 | -18% | -8% | 4875 | -30% | -33% | 4778 | -34% | -48% | 22% of 4889 | +18753% |
| soltracker | 12756 | 12737 | -19% | -51% | 12655 | -32% | -60% | 12282 | -35% | -64% | 16% of 12744 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18584 | 18557 | -18% | -43% | 18461 | -31% | -57% | 18000 | -35% | -62% | 18% of 18568 | +5026% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5791 | 5782 | -14% | -40% | 5745 | -40% | -61% | 5586 | -41% | -65% | 23% of 5786 | +15955% |
| pass | 12793 | 12775 | -20% | -44% | 12716 | -28% | -56% | 12414 | -32% | -61% | 16% of 12782 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14303 | 14280 | -20% | -51% | 14196 | -34% | -61% | 13789 | -37% | -65% | 17% of 14288 | +102% |
| yes | 4281 | 4277 | -11% | -2% | 4265 | -23% | -10% | 4211 | -27% | -19% | 24% of 4280 | +21421% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13665 | 13642 | -18% | -49% | 13560 | -32% | -59% | 13196 | -35% | -63% | 17% of 13653 | +102% |
| yes | 4893 | 4889 | -18% | -8% | 4875 | -30% | -33% | 4778 | -34% | -48% | 22% of 4889 | +18753% |
