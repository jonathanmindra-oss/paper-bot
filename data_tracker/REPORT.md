# Coin tracker

Updated 2026-12-26 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18167 (each once, at first sight)
- Scam filter: 12516 pass, 5651 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4808 | 4800 | -17% | -7% | 4775 | -30% | -31% | 4692 | -34% | -46% | 22% of 4800 | +19145% |
| soltracker | 12419 | 12398 | -19% | -51% | 12254 | -32% | -60% | 11931 | -35% | -64% | 16% of 12405 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18167 | 18136 | -18% | -43% | 17969 | -31% | -57% | 17573 | -34% | -62% | 18% of 18147 | +5162% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5651 | 5644 | -13% | -39% | 5578 | -39% | -61% | 5446 | -41% | -65% | 23% of 5648 | +16430% |
| pass | 12516 | 12492 | -19% | -44% | 12391 | -27% | -56% | 12127 | -31% | -61% | 16% of 12499 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13937 | 13911 | -20% | -51% | 13761 | -33% | -61% | 13425 | -37% | -65% | 17% of 13919 | +102% |
| yes | 4230 | 4225 | -10% | -2% | 4208 | -23% | -9% | 4148 | -27% | -18% | 23% of 4228 | +21710% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13333 | 13310 | -18% | -49% | 13168 | -31% | -59% | 12855 | -34% | -63% | 17% of 13321 | +102% |
| yes | 4808 | 4800 | -17% | -7% | 4775 | -30% | -31% | 4692 | -34% | -46% | 22% of 4800 | +19145% |
