# Coin tracker

Updated 2026-12-29 11:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19724 (each once, at first sight)
- Scam filter: 13496 pass, 6228 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5127 | 5121 | -18% | -10% | 5100 | -31% | -37% | 4990 | -34% | -53% | 22% of 5121 | +18671% |
| soltracker | 13680 | 13652 | -19% | -51% | 13582 | -33% | -60% | 13166 | -36% | -64% | 16% of 13659 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19724 | 19686 | -18% | -43% | 19595 | -32% | -58% | 19079 | -35% | -63% | 18% of 19697 | +4933% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6228 | 6217 | -14% | -40% | 6179 | -40% | -61% | 5991 | -42% | -65% | 23% of 6221 | +14841% |
| pass | 13496 | 13469 | -20% | -44% | 13416 | -28% | -56% | 13088 | -32% | -62% | 16% of 13476 | +368% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15282 | 15250 | -20% | -51% | 15176 | -34% | -61% | 14732 | -38% | -65% | 17% of 15258 | +100% |
| yes | 4442 | 4436 | -11% | -2% | 4419 | -24% | -11% | 4347 | -27% | -20% | 24% of 4439 | +21534% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14571 | 14539 | -18% | -49% | 14469 | -32% | -59% | 14063 | -36% | -63% | 17% of 14550 | +100% |
| yes | 5127 | 5121 | -18% | -10% | 5100 | -31% | -37% | 4990 | -34% | -53% | 22% of 5121 | +18671% |
