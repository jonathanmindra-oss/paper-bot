# Coin tracker

Updated 2026-12-25 15:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17437 (each once, at first sight)
- Scam filter: 12052 pass, 5385 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4669 | 4661 | -17% | -6% | 4641 | -29% | -29% | 4556 | -33% | -43% | 21% of 4661 | +19695% |
| soltracker | 11812 | 11784 | -18% | -51% | 11702 | -32% | -60% | 11330 | -34% | -64% | 16% of 11791 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17437 | 17397 | -17% | -43% | 17295 | -30% | -57% | 16839 | -33% | -62% | 18% of 17408 | +5360% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5385 | 5372 | -13% | -38% | 5338 | -39% | -60% | 5158 | -40% | -65% | 23% of 5376 | +17165% |
| pass | 12052 | 12025 | -19% | -44% | 11957 | -27% | -56% | 11681 | -30% | -61% | 16% of 12032 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13299 | 13267 | -19% | -51% | 13178 | -33% | -61% | 12784 | -36% | -65% | 17% of 13275 | +104% |
| yes | 4138 | 4130 | -10% | -2% | 4117 | -23% | -9% | 4055 | -27% | -17% | 23% of 4133 | +22188% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12742 | 12710 | -17% | -49% | 12628 | -31% | -59% | 12257 | -34% | -63% | 17% of 12721 | +104% |
| yes | 4669 | 4661 | -17% | -6% | 4641 | -29% | -29% | 4556 | -33% | -43% | 21% of 4661 | +19695% |
