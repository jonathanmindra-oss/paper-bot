# Coin tracker

Updated 2026-12-29 09:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19687 (each once, at first sight)
- Scam filter: 13467 pass, 6220 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5118 | 5114 | -18% | -10% | 5095 | -31% | -37% | 4986 | -34% | -52% | 22% of 5114 | +18689% |
| soltracker | 13652 | 13626 | -19% | -51% | 13546 | -33% | -60% | 13127 | -36% | -64% | 16% of 13633 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19687 | 19653 | -18% | -43% | 19554 | -32% | -58% | 19036 | -35% | -63% | 18% of 19664 | +4943% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6220 | 6202 | -14% | -40% | 6162 | -40% | -61% | 5974 | -42% | -65% | 23% of 6206 | +14882% |
| pass | 13467 | 13451 | -20% | -44% | 13392 | -28% | -56% | 13062 | -32% | -62% | 16% of 13458 | +369% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15250 | 15223 | -20% | -51% | 15140 | -34% | -61% | 14691 | -38% | -65% | 17% of 15231 | +100% |
| yes | 4437 | 4430 | -11% | -2% | 4414 | -24% | -11% | 4345 | -27% | -20% | 24% of 4433 | +21558% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14543 | 14513 | -18% | -49% | 14433 | -32% | -59% | 14024 | -36% | -63% | 17% of 14524 | +100% |
| yes | 5118 | 5114 | -18% | -10% | 5095 | -31% | -37% | 4986 | -34% | -52% | 22% of 5114 | +18689% |
