# Coin tracker

Updated 2026-12-30 23:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20657 (each once, at first sight)
- Scam filter: 14093 pass, 6564 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5337 | 5329 | -18% | -11% | 5292 | -31% | -40% | 5204 | -35% | -57% | 23% of 5329 | +17997% |
| soltracker | 14415 | 14389 | -20% | -51% | 14273 | -34% | -60% | 13975 | -37% | -64% | 16% of 14396 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20657 | 20619 | -18% | -44% | 20470 | -32% | -58% | 20088 | -36% | -63% | 18% of 20630 | +4725% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6564 | 6553 | -15% | -41% | 6506 | -40% | -60% | 6372 | -43% | -65% | 23% of 6557 | +14100% |
| pass | 14093 | 14066 | -20% | -44% | 13964 | -29% | -56% | 13716 | -33% | -62% | 16% of 14073 | +357% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16068 | 16039 | -21% | -51% | 15917 | -35% | -61% | 15591 | -38% | -65% | 17% of 16047 | +99% |
| yes | 4589 | 4580 | -11% | -2% | 4553 | -24% | -12% | 4497 | -28% | -21% | 25% of 4583 | +20902% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15294 | 15264 | -19% | -48% | 15152 | -33% | -59% | 14858 | -36% | -63% | 17% of 15275 | +99% |
| yes | 5337 | 5329 | -18% | -11% | 5292 | -31% | -40% | 5204 | -35% | -57% | 23% of 5329 | +17997% |
