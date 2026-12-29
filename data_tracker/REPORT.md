# Coin tracker

Updated 2026-12-29 13:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19769 (each once, at first sight)
- Scam filter: 13523 pass, 6246 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5135 | 5131 | -18% | -10% | 5111 | -31% | -37% | 4999 | -34% | -53% | 22% of 5131 | +18631% |
| soltracker | 13717 | 13688 | -19% | -51% | 13609 | -33% | -60% | 13203 | -36% | -64% | 16% of 13695 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19769 | 19732 | -18% | -43% | 19633 | -32% | -58% | 19125 | -35% | -63% | 18% of 19743 | +4923% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6246 | 6232 | -14% | -40% | 6199 | -40% | -61% | 6005 | -43% | -65% | 23% of 6236 | +14793% |
| pass | 13523 | 13500 | -20% | -44% | 13434 | -28% | -56% | 13120 | -32% | -62% | 16% of 13507 | +368% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15322 | 15291 | -20% | -51% | 15204 | -34% | -61% | 14772 | -38% | -65% | 17% of 15299 | +100% |
| yes | 4447 | 4441 | -11% | -2% | 4429 | -24% | -11% | 4353 | -27% | -20% | 24% of 4444 | +21485% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14608 | 14575 | -18% | -49% | 14496 | -32% | -59% | 14100 | -36% | -63% | 17% of 14586 | +100% |
| yes | 5135 | 5131 | -18% | -10% | 5111 | -31% | -37% | 4999 | -34% | -53% | 22% of 5131 | +18631% |
