# Coin tracker

Updated 2026-12-25 16:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17473 (each once, at first sight)
- Scam filter: 12064 pass, 5409 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4673 | 4669 | -17% | -6% | 4642 | -29% | -29% | 4558 | -33% | -43% | 21% of 4669 | +19691% |
| soltracker | 11844 | 11805 | -18% | -51% | 11721 | -32% | -60% | 11350 | -34% | -64% | 16% of 11812 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17473 | 17426 | -17% | -43% | 17315 | -30% | -57% | 16861 | -33% | -62% | 18% of 17437 | +5354% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5409 | 5381 | -13% | -38% | 5344 | -39% | -60% | 5166 | -40% | -65% | 23% of 5385 | +17146% |
| pass | 12064 | 12045 | -19% | -44% | 11971 | -27% | -56% | 11695 | -30% | -61% | 16% of 12052 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13332 | 13291 | -19% | -51% | 13198 | -33% | -61% | 12805 | -36% | -65% | 17% of 13299 | +104% |
| yes | 4141 | 4135 | -10% | -2% | 4117 | -23% | -9% | 4056 | -27% | -17% | 23% of 4138 | +22188% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12774 | 12731 | -17% | -49% | 12647 | -31% | -59% | 12277 | -34% | -63% | 17% of 12742 | +104% |
| yes | 4673 | 4669 | -17% | -6% | 4642 | -29% | -29% | 4558 | -33% | -43% | 21% of 4669 | +19691% |
