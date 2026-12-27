# Coin tracker

Updated 2026-12-27 19:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18719 (each once, at first sight)
- Scam filter: 12867 pass, 5852 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4922 | 4913 | -18% | -8% | 4887 | -30% | -33% | 4800 | -34% | -48% | 22% of 4913 | +18707% |
| soltracker | 12866 | 12828 | -19% | -51% | 12728 | -33% | -60% | 12401 | -36% | -64% | 16% of 12835 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18719 | 18670 | -18% | -43% | 18546 | -31% | -57% | 18139 | -35% | -63% | 18% of 18681 | +5003% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5852 | 5829 | -14% | -40% | 5777 | -40% | -61% | 5645 | -42% | -65% | 23% of 5833 | +15867% |
| pass | 12867 | 12841 | -20% | -44% | 12769 | -28% | -56% | 12494 | -32% | -61% | 16% of 12848 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14422 | 14381 | -20% | -51% | 14271 | -34% | -61% | 13914 | -37% | -65% | 17% of 14389 | +101% |
| yes | 4297 | 4289 | -10% | -2% | 4275 | -23% | -10% | 4225 | -27% | -19% | 24% of 4292 | +21370% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13771 | 13731 | -18% | -49% | 13633 | -32% | -59% | 13313 | -35% | -63% | 17% of 13742 | +102% |
| yes | 4922 | 4913 | -18% | -8% | 4887 | -30% | -33% | 4800 | -34% | -48% | 22% of 4913 | +18707% |
