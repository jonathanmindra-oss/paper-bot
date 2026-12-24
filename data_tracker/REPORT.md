# Coin tracker

Updated 2026-12-24 17:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16904 (each once, at first sight)
- Scam filter: 11723 pass, 5181 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4565 | 4557 | -17% | -6% | 4529 | -29% | -26% | 4432 | -32% | -40% | 21% of 4557 | +20180% |
| soltracker | 11382 | 11347 | -18% | -51% | 11251 | -31% | -60% | 10825 | -33% | -64% | 16% of 11354 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16904 | 16857 | -17% | -42% | 16734 | -30% | -57% | 16216 | -33% | -62% | 18% of 16868 | +5537% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5181 | 5165 | -13% | -38% | 5110 | -38% | -60% | 4899 | -40% | -65% | 23% of 5169 | +17925% |
| pass | 11723 | 11692 | -19% | -43% | 11624 | -26% | -56% | 11317 | -30% | -61% | 16% of 11699 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12838 | 12801 | -19% | -51% | 12697 | -32% | -61% | 12246 | -35% | -65% | 17% of 12809 | +105% |
| yes | 4066 | 4056 | -10% | -1% | 4037 | -23% | -8% | 3970 | -26% | -17% | 23% of 4059 | +22626% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12313 | 12274 | -17% | -49% | 12179 | -30% | -59% | 11758 | -33% | -63% | 17% of 12285 | +104% |
| yes | 4565 | 4557 | -17% | -6% | 4529 | -29% | -26% | 4432 | -32% | -40% | 21% of 4557 | +20180% |
