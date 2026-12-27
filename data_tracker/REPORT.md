# Coin tracker

Updated 2026-12-27 06:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18429 (each once, at first sight)
- Scam filter: 12696 pass, 5733 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4871 | 4867 | -18% | -8% | 4837 | -30% | -32% | 4753 | -34% | -47% | 22% of 4867 | +18900% |
| soltracker | 12622 | 12597 | -19% | -51% | 12514 | -33% | -60% | 12109 | -35% | -64% | 16% of 12604 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18429 | 18396 | -18% | -43% | 18286 | -31% | -57% | 17807 | -34% | -63% | 18% of 18407 | +5073% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5733 | 5723 | -14% | -39% | 5690 | -39% | -61% | 5522 | -41% | -65% | 23% of 5727 | +16109% |
| pass | 12696 | 12673 | -20% | -44% | 12596 | -28% | -56% | 12285 | -32% | -61% | 16% of 12680 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14163 | 14135 | -20% | -51% | 14042 | -34% | -61% | 13612 | -37% | -65% | 17% of 14143 | +102% |
| yes | 4266 | 4261 | -11% | -2% | 4244 | -23% | -10% | 4195 | -27% | -19% | 24% of 4264 | +21526% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13532 | 13503 | -18% | -49% | 13423 | -32% | -59% | 13028 | -35% | -63% | 17% of 13514 | +102% |
| yes | 4871 | 4867 | -18% | -8% | 4837 | -30% | -32% | 4753 | -34% | -47% | 22% of 4867 | +18900% |
