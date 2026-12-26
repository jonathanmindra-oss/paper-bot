# Coin tracker

Updated 2026-12-26 00:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17683 (each once, at first sight)
- Scam filter: 12204 pass, 5479 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4719 | 4712 | -17% | -7% | 4680 | -29% | -29% | 4607 | -34% | -44% | 21% of 4712 | +19532% |
| soltracker | 12014 | 11985 | -18% | -51% | 11883 | -32% | -60% | 11529 | -34% | -64% | 16% of 11992 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17683 | 17644 | -17% | -43% | 17514 | -31% | -57% | 17088 | -34% | -62% | 18% of 17655 | +5294% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5479 | 5467 | -13% | -38% | 5428 | -39% | -60% | 5251 | -40% | -65% | 23% of 5471 | +16882% |
| pass | 12204 | 12177 | -19% | -44% | 12086 | -27% | -56% | 11837 | -31% | -61% | 16% of 12184 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13510 | 13480 | -20% | -51% | 13371 | -33% | -61% | 13001 | -36% | -65% | 17% of 13488 | +103% |
| yes | 4173 | 4164 | -10% | -2% | 4143 | -23% | -9% | 4087 | -27% | -18% | 23% of 4167 | +22049% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12938 | 12906 | -17% | -49% | 12808 | -31% | -59% | 12455 | -34% | -63% | 17% of 12917 | +103% |
| yes | 4719 | 4712 | -17% | -7% | 4680 | -29% | -29% | 4607 | -34% | -44% | 21% of 4712 | +19532% |
