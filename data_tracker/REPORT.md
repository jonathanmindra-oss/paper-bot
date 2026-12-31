# Coin tracker

Updated 2026-12-31 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21095 (each once, at first sight)
- Scam filter: 14392 pass, 6703 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5445 | 5437 | -19% | -12% | 5408 | -32% | -42% | 5313 | -35% | -59% | 23% of 5437 | +17613% |
| soltracker | 14749 | 14726 | -19% | -50% | 14651 | -33% | -59% | 14338 | -37% | -64% | 15% of 14733 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21095 | 21060 | -18% | -44% | 20957 | -32% | -58% | 20556 | -36% | -63% | 18% of 21071 | +4618% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6703 | 6693 | -15% | -41% | 6662 | -40% | -60% | 6534 | -43% | -65% | 23% of 6697 | +13771% |
| pass | 14392 | 14367 | -20% | -44% | 14295 | -28% | -56% | 14022 | -33% | -62% | 16% of 14374 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16426 | 16400 | -20% | -51% | 16316 | -34% | -60% | 15984 | -38% | -65% | 17% of 16408 | +99% |
| yes | 4669 | 4660 | -11% | -2% | 4641 | -24% | -12% | 4572 | -27% | -22% | 25% of 4663 | +20508% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15624 | 15597 | -18% | -48% | 15523 | -32% | -58% | 15217 | -36% | -63% | 17% of 15608 | +99% |
| yes | 5445 | 5437 | -19% | -12% | 5408 | -32% | -42% | 5313 | -35% | -59% | 23% of 5437 | +17613% |
