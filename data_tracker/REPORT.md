# Coin tracker

Updated 2026-12-27 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18606 (each once, at first sight)
- Scam filter: 12807 pass, 5799 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4901 | 4890 | -18% | -8% | 4877 | -30% | -33% | 4783 | -34% | -48% | 22% of 4890 | +18745% |
| soltracker | 12771 | 12749 | -19% | -51% | 12660 | -32% | -60% | 12292 | -35% | -64% | 16% of 12756 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18606 | 18570 | -18% | -43% | 18468 | -31% | -57% | 18015 | -35% | -62% | 18% of 18581 | +5024% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5799 | 5787 | -14% | -40% | 5748 | -39% | -61% | 5589 | -41% | -65% | 23% of 5791 | +15947% |
| pass | 12807 | 12783 | -20% | -44% | 12720 | -28% | -56% | 12426 | -32% | -61% | 16% of 12790 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14321 | 14293 | -20% | -51% | 14201 | -34% | -61% | 13801 | -37% | -65% | 17% of 14301 | +102% |
| yes | 4285 | 4277 | -11% | -2% | 4267 | -23% | -10% | 4214 | -27% | -19% | 24% of 4280 | +21410% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13679 | 13654 | -18% | -49% | 13565 | -32% | -59% | 13206 | -35% | -63% | 17% of 13665 | +102% |
| yes | 4901 | 4890 | -18% | -8% | 4877 | -30% | -33% | 4783 | -34% | -48% | 22% of 4890 | +18745% |
