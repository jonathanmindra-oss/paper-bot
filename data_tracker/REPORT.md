# Coin tracker

Updated 2026-12-30 21:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20605 (each once, at first sight)
- Scam filter: 14054 pass, 6551 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5324 | 5316 | -18% | -11% | 5279 | -31% | -40% | 5190 | -35% | -57% | 23% of 5316 | +18041% |
| soltracker | 14373 | 14348 | -20% | -51% | 14240 | -34% | -60% | 13928 | -37% | -64% | 16% of 14355 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20605 | 20568 | -18% | -44% | 20424 | -32% | -58% | 20027 | -36% | -63% | 18% of 20579 | +4736% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6551 | 6538 | -15% | -40% | 6489 | -40% | -61% | 6354 | -43% | -65% | 23% of 6542 | +14136% |
| pass | 14054 | 14030 | -20% | -44% | 13935 | -29% | -56% | 13673 | -32% | -62% | 16% of 14037 | +357% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16023 | 15994 | -21% | -51% | 15879 | -35% | -61% | 15540 | -38% | -65% | 17% of 16002 | +99% |
| yes | 4582 | 4574 | -11% | -2% | 4545 | -24% | -12% | 4487 | -28% | -21% | 25% of 4577 | +20939% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15255 | 15226 | -19% | -48% | 15119 | -33% | -59% | 14811 | -36% | -63% | 17% of 15237 | +99% |
| yes | 5324 | 5316 | -18% | -11% | 5279 | -31% | -40% | 5190 | -35% | -57% | 23% of 5316 | +18041% |
