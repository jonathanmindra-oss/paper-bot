# Coin tracker

Updated 2026-12-31 00:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20684 (each once, at first sight)
- Scam filter: 14119 pass, 6565 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5344 | 5337 | -18% | -11% | 5303 | -31% | -40% | 5214 | -35% | -57% | 23% of 5337 | +17960% |
| soltracker | 14435 | 14408 | -20% | -51% | 14317 | -34% | -60% | 13997 | -37% | -64% | 16% of 14415 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20684 | 20646 | -19% | -44% | 20525 | -32% | -58% | 20120 | -36% | -63% | 18% of 20657 | +4713% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6565 | 6560 | -15% | -41% | 6522 | -40% | -60% | 6383 | -43% | -65% | 23% of 6564 | +14065% |
| pass | 14119 | 14086 | -20% | -44% | 14003 | -29% | -56% | 13737 | -33% | -62% | 16% of 14093 | +356% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16089 | 16060 | -21% | -51% | 15962 | -35% | -60% | 15618 | -38% | -65% | 17% of 16068 | +99% |
| yes | 4595 | 4586 | -11% | -2% | 4563 | -24% | -12% | 4502 | -28% | -21% | 25% of 4589 | +20857% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15314 | 15283 | -19% | -48% | 15196 | -33% | -59% | 14880 | -36% | -63% | 17% of 15294 | +99% |
| yes | 5344 | 5337 | -18% | -11% | 5303 | -31% | -40% | 5214 | -35% | -57% | 23% of 5337 | +17960% |
