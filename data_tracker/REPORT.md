# Coin tracker

Updated 2026-12-30 22:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20642 (each once, at first sight)
- Scam filter: 14080 pass, 6562 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5333 | 5327 | -18% | -11% | 5289 | -31% | -40% | 5199 | -35% | -57% | 23% of 5327 | +18008% |
| soltracker | 14404 | 14378 | -20% | -51% | 14265 | -34% | -60% | 13964 | -37% | -64% | 16% of 14385 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20642 | 20607 | -18% | -44% | 20459 | -32% | -58% | 20072 | -36% | -63% | 18% of 20618 | +4728% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6562 | 6551 | -15% | -41% | 6503 | -40% | -60% | 6369 | -43% | -65% | 23% of 6555 | +14106% |
| pass | 14080 | 14056 | -20% | -44% | 13956 | -29% | -56% | 13703 | -33% | -62% | 16% of 14063 | +357% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16056 | 16028 | -21% | -51% | 15907 | -35% | -61% | 15577 | -38% | -65% | 17% of 16036 | +99% |
| yes | 4586 | 4579 | -11% | -2% | 4552 | -24% | -12% | 4495 | -28% | -21% | 25% of 4582 | +20907% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15283 | 15254 | -19% | -48% | 15144 | -33% | -59% | 14847 | -36% | -63% | 17% of 15265 | +99% |
| yes | 5333 | 5327 | -18% | -11% | 5289 | -31% | -40% | 5199 | -35% | -57% | 23% of 5327 | +18008% |
