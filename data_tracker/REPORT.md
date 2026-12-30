# Coin tracker

Updated 2026-12-30 16:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20452 (each once, at first sight)
- Scam filter: 13952 pass, 6500 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5287 | 5279 | -18% | -11% | 5255 | -31% | -40% | 5148 | -35% | -56% | 23% of 5279 | +18123% |
| soltracker | 14256 | 14238 | -20% | -51% | 14159 | -34% | -60% | 13785 | -37% | -64% | 16% of 14245 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20452 | 20422 | -19% | -44% | 20320 | -32% | -58% | 19845 | -36% | -63% | 18% of 20433 | +4759% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6500 | 6489 | -15% | -40% | 6456 | -40% | -61% | 6282 | -43% | -65% | 23% of 6493 | +14208% |
| pass | 13952 | 13933 | -20% | -44% | 13864 | -29% | -56% | 13563 | -32% | -61% | 16% of 13940 | +359% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15899 | 15877 | -21% | -51% | 15788 | -35% | -61% | 15389 | -38% | -65% | 17% of 15885 | +99% |
| yes | 4553 | 4545 | -11% | -2% | 4532 | -24% | -12% | 4456 | -28% | -21% | 24% of 4548 | +20999% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15139 | 15117 | -19% | -48% | 15039 | -33% | -59% | 14671 | -36% | -63% | 17% of 15128 | +99% |
| yes | 5287 | 5279 | -18% | -11% | 5255 | -31% | -40% | 5148 | -35% | -56% | 23% of 5279 | +18123% |
