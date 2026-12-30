# Coin tracker

Updated 2026-12-30 20:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20581 (each once, at first sight)
- Scam filter: 14039 pass, 6542 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5318 | 5312 | -18% | -11% | 5270 | -31% | -40% | 5184 | -35% | -57% | 23% of 5312 | +18072% |
| soltracker | 14355 | 14325 | -20% | -51% | 14227 | -34% | -60% | 13899 | -37% | -64% | 16% of 14332 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20581 | 20542 | -18% | -44% | 20403 | -32% | -58% | 19992 | -36% | -63% | 18% of 20553 | +4740% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6542 | 6530 | -14% | -40% | 6486 | -40% | -61% | 6343 | -43% | -65% | 23% of 6534 | +14143% |
| pass | 14039 | 14012 | -20% | -44% | 13917 | -29% | -56% | 13649 | -32% | -61% | 16% of 14019 | +357% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16004 | 15970 | -21% | -51% | 15863 | -35% | -61% | 15510 | -38% | -65% | 17% of 15978 | +99% |
| yes | 4577 | 4572 | -11% | -2% | 4540 | -24% | -12% | 4482 | -28% | -21% | 25% of 4575 | +20962% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15237 | 15204 | -19% | -48% | 15107 | -33% | -59% | 14782 | -36% | -63% | 17% of 15215 | +99% |
| yes | 5318 | 5312 | -18% | -11% | 5270 | -31% | -40% | 5184 | -35% | -57% | 23% of 5312 | +18072% |
