# Coin tracker

Updated 2026-12-29 09:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19676 (each once, at first sight)
- Scam filter: 13463 pass, 6213 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5116 | 5113 | -18% | -10% | 5091 | -31% | -37% | 4985 | -34% | -52% | 22% of 5113 | +18704% |
| soltracker | 13643 | 13621 | -19% | -51% | 13540 | -33% | -60% | 13127 | -36% | -64% | 16% of 13628 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19676 | 19647 | -18% | -43% | 19544 | -32% | -58% | 19035 | -35% | -63% | 18% of 19658 | +4945% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6213 | 6201 | -14% | -40% | 6156 | -40% | -61% | 5974 | -42% | -65% | 23% of 6205 | +14896% |
| pass | 13463 | 13446 | -20% | -44% | 13388 | -28% | -56% | 13061 | -32% | -62% | 16% of 13453 | +369% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15241 | 15217 | -20% | -51% | 15134 | -34% | -61% | 14691 | -38% | -65% | 17% of 15225 | +100% |
| yes | 4435 | 4430 | -11% | -2% | 4410 | -24% | -11% | 4344 | -27% | -20% | 24% of 4433 | +21577% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14534 | 14508 | -18% | -49% | 14427 | -32% | -59% | 14024 | -36% | -63% | 17% of 14519 | +100% |
| yes | 5116 | 5113 | -18% | -10% | 5091 | -31% | -37% | 4985 | -34% | -52% | 22% of 5113 | +18704% |
