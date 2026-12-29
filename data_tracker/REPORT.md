# Coin tracker

Updated 2026-12-29 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19664 (each once, at first sight)
- Scam filter: 13458 pass, 6206 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5114 | 5112 | -18% | -10% | 5089 | -31% | -37% | 4983 | -34% | -52% | 22% of 5112 | +18711% |
| soltracker | 13633 | 13614 | -19% | -51% | 13536 | -33% | -60% | 13120 | -36% | -64% | 16% of 13621 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19664 | 19639 | -18% | -43% | 19538 | -32% | -58% | 19026 | -35% | -63% | 18% of 19650 | +4947% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6206 | 6199 | -14% | -40% | 6155 | -40% | -61% | 5971 | -42% | -65% | 23% of 6203 | +14899% |
| pass | 13458 | 13440 | -20% | -44% | 13383 | -28% | -56% | 13055 | -32% | -62% | 16% of 13447 | +369% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15231 | 15209 | -20% | -51% | 15129 | -34% | -61% | 14683 | -38% | -65% | 17% of 15217 | +100% |
| yes | 4433 | 4430 | -11% | -2% | 4409 | -24% | -11% | 4343 | -27% | -20% | 24% of 4433 | +21582% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14524 | 14501 | -18% | -49% | 14423 | -32% | -59% | 14017 | -36% | -63% | 17% of 14512 | +100% |
| yes | 5114 | 5112 | -18% | -10% | 5089 | -31% | -37% | 4983 | -34% | -52% | 22% of 5112 | +18711% |
