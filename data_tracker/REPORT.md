# Coin tracker

Updated 2026-12-30 16:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20467 (each once, at first sight)
- Scam filter: 13960 pass, 6507 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5288 | 5279 | -18% | -11% | 5255 | -31% | -40% | 5149 | -35% | -56% | 23% of 5279 | +18123% |
| soltracker | 14270 | 14238 | -20% | -51% | 14167 | -34% | -60% | 13785 | -37% | -64% | 16% of 14245 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20467 | 20422 | -19% | -44% | 20328 | -32% | -58% | 19846 | -36% | -63% | 18% of 20433 | +4758% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6507 | 6489 | -15% | -40% | 6458 | -40% | -61% | 6282 | -43% | -65% | 23% of 6493 | +14203% |
| pass | 13960 | 13933 | -20% | -44% | 13870 | -29% | -56% | 13564 | -32% | -61% | 16% of 13940 | +358% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15912 | 15877 | -21% | -51% | 15796 | -35% | -61% | 15389 | -38% | -65% | 17% of 15885 | +99% |
| yes | 4555 | 4545 | -11% | -2% | 4532 | -24% | -12% | 4457 | -27% | -21% | 24% of 4548 | +20999% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15153 | 15117 | -19% | -48% | 15047 | -33% | -59% | 14671 | -36% | -63% | 17% of 15128 | +99% |
| yes | 5288 | 5279 | -18% | -11% | 5255 | -31% | -40% | 5149 | -35% | -56% | 23% of 5279 | +18123% |
