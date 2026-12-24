# Coin tracker

Updated 2026-12-24 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16610 (each once, at first sight)
- Scam filter: 11552 pass, 5058 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4511 | 4507 | -17% | -6% | 4468 | -29% | -25% | 4379 | -33% | -40% | 21% of 4507 | +20455% |
| soltracker | 11139 | 11106 | -18% | -51% | 10964 | -31% | -60% | 10570 | -34% | -64% | 16% of 11113 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16610 | 16569 | -17% | -42% | 16390 | -30% | -57% | 15909 | -33% | -62% | 18% of 16580 | +5651% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5058 | 5041 | -13% | -36% | 4976 | -38% | -60% | 4791 | -39% | -65% | 23% of 5045 | +18406% |
| pass | 11552 | 11528 | -19% | -43% | 11414 | -26% | -56% | 11118 | -30% | -61% | 16% of 11535 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12581 | 12547 | -19% | -51% | 12392 | -32% | -61% | 11971 | -35% | -65% | 17% of 12555 | +105% |
| yes | 4029 | 4022 | -10% | -1% | 3998 | -22% | -8% | 3938 | -26% | -16% | 23% of 4025 | +22846% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12073 | 12036 | -17% | -48% | 11896 | -30% | -59% | 11504 | -33% | -63% | 17% of 12047 | +105% |
| yes | 4511 | 4507 | -17% | -6% | 4468 | -29% | -25% | 4379 | -33% | -40% | 21% of 4507 | +20455% |
