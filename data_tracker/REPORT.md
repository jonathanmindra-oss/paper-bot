# Coin tracker

Updated 2026-12-25 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17385 (each once, at first sight)
- Scam filter: 12020 pass, 5365 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4656 | 4652 | -17% | -6% | 4636 | -30% | -29% | 4542 | -33% | -43% | 21% of 4652 | +19716% |
| soltracker | 11773 | 11748 | -18% | -51% | 11661 | -32% | -60% | 11286 | -34% | -64% | 16% of 11755 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17385 | 17352 | -17% | -43% | 17249 | -30% | -57% | 16781 | -33% | -62% | 18% of 17363 | +5374% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5365 | 5355 | -13% | -38% | 5320 | -39% | -60% | 5131 | -40% | -65% | 23% of 5359 | +17223% |
| pass | 12020 | 11997 | -19% | -44% | 11929 | -27% | -56% | 11650 | -30% | -61% | 16% of 12004 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13256 | 13229 | -19% | -51% | 13135 | -33% | -61% | 12735 | -35% | -65% | 17% of 13237 | +104% |
| yes | 4129 | 4123 | -10% | -2% | 4114 | -23% | -9% | 4046 | -26% | -17% | 23% of 4126 | +22204% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12703 | 12674 | -17% | -49% | 12587 | -31% | -59% | 12213 | -33% | -63% | 17% of 12685 | +104% |
| yes | 4656 | 4652 | -17% | -6% | 4636 | -30% | -29% | 4542 | -33% | -43% | 21% of 4652 | +19716% |
