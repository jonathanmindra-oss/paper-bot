# Coin tracker

Updated 2026-12-29 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19839 (each once, at first sight)
- Scam filter: 13557 pass, 6282 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5146 | 5142 | -18% | -10% | 5119 | -31% | -37% | 5011 | -35% | -53% | 22% of 5142 | +18602% |
| soltracker | 13776 | 13735 | -19% | -51% | 13647 | -33% | -60% | 13274 | -36% | -64% | 16% of 13742 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19839 | 19790 | -18% | -43% | 19679 | -32% | -58% | 19207 | -35% | -63% | 18% of 19801 | +4912% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6282 | 6259 | -14% | -40% | 6216 | -40% | -61% | 6043 | -43% | -65% | 23% of 6263 | +14753% |
| pass | 13557 | 13531 | -20% | -44% | 13463 | -28% | -56% | 13164 | -32% | -61% | 16% of 13538 | +367% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15381 | 15341 | -20% | -51% | 15245 | -34% | -61% | 14849 | -38% | -65% | 17% of 15349 | +100% |
| yes | 4458 | 4449 | -11% | -2% | 4434 | -24% | -11% | 4358 | -27% | -20% | 24% of 4452 | +21461% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14667 | 14622 | -18% | -49% | 14534 | -32% | -59% | 14170 | -36% | -63% | 17% of 14633 | +100% |
| yes | 5146 | 5142 | -18% | -10% | 5119 | -31% | -37% | 5011 | -35% | -53% | 22% of 5142 | +18602% |
