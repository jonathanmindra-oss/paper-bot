# Coin tracker

Updated 2026-12-29 12:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19743 (each once, at first sight)
- Scam filter: 13507 pass, 6236 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5131 | 5126 | -18% | -10% | 5106 | -31% | -37% | 4993 | -34% | -53% | 22% of 5126 | +18649% |
| soltracker | 13695 | 13673 | -19% | -51% | 13599 | -33% | -60% | 13180 | -36% | -64% | 16% of 13680 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19743 | 19712 | -18% | -43% | 19618 | -32% | -58% | 19096 | -35% | -63% | 18% of 19723 | +4927% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6236 | 6224 | -14% | -40% | 6192 | -40% | -61% | 5997 | -42% | -65% | 23% of 6228 | +14810% |
| pass | 13507 | 13488 | -20% | -44% | 13426 | -28% | -56% | 13099 | -32% | -62% | 16% of 13495 | +368% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15299 | 15273 | -20% | -51% | 15194 | -34% | -61% | 14747 | -38% | -65% | 17% of 15281 | +100% |
| yes | 4444 | 4439 | -11% | -2% | 4424 | -24% | -11% | 4349 | -27% | -20% | 24% of 4442 | +21509% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14586 | 14560 | -18% | -49% | 14486 | -32% | -59% | 14077 | -36% | -63% | 17% of 14571 | +100% |
| yes | 5131 | 5126 | -18% | -10% | 5106 | -31% | -37% | 4993 | -34% | -53% | 22% of 5126 | +18649% |
