# Coin tracker

Updated 2026-12-29 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19878 (each once, at first sight)
- Scam filter: 13585 pass, 6293 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5155 | 5147 | -18% | -10% | 5125 | -31% | -37% | 5027 | -35% | -53% | 22% of 5147 | +18580% |
| soltracker | 13808 | 13782 | -19% | -51% | 13660 | -33% | -60% | 13309 | -36% | -64% | 16% of 13789 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19878 | 19841 | -18% | -43% | 19698 | -32% | -58% | 19256 | -35% | -63% | 18% of 19852 | +4907% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6293 | 6281 | -14% | -40% | 6218 | -40% | -61% | 6067 | -43% | -65% | 23% of 6285 | +14748% |
| pass | 13585 | 13560 | -20% | -44% | 13480 | -28% | -56% | 13189 | -32% | -61% | 16% of 13567 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15416 | 15385 | -20% | -51% | 15260 | -34% | -61% | 14889 | -38% | -65% | 17% of 15393 | +100% |
| yes | 4462 | 4456 | -11% | -2% | 4438 | -24% | -11% | 4367 | -27% | -20% | 24% of 4459 | +21442% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14697 | 14668 | -18% | -49% | 14547 | -32% | -59% | 14203 | -36% | -63% | 17% of 14679 | +100% |
| yes | 5155 | 5147 | -18% | -10% | 5125 | -31% | -37% | 5027 | -35% | -53% | 22% of 5147 | +18580% |
