# Coin tracker

Updated 2026-12-31 21:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21118 (each once, at first sight)
- Scam filter: 14412 pass, 6706 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5452 | 5445 | -19% | -12% | 5411 | -32% | -43% | 5321 | -35% | -59% | 23% of 5445 | +17604% |
| soltracker | 14765 | 14742 | -19% | -50% | 14673 | -33% | -59% | 14359 | -37% | -64% | 15% of 14749 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21118 | 21084 | -18% | -44% | 20982 | -32% | -58% | 20584 | -36% | -63% | 18% of 21095 | +4612% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6706 | 6699 | -15% | -41% | 6671 | -40% | -60% | 6542 | -43% | -65% | 23% of 6703 | +13753% |
| pass | 14412 | 14385 | -20% | -44% | 14311 | -28% | -56% | 14042 | -33% | -62% | 16% of 14392 | +351% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16442 | 16418 | -20% | -51% | 16339 | -34% | -60% | 16006 | -38% | -65% | 17% of 16426 | +99% |
| yes | 4676 | 4666 | -11% | -2% | 4643 | -24% | -12% | 4578 | -27% | -22% | 25% of 4669 | +20499% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15640 | 15613 | -18% | -48% | 15545 | -32% | -58% | 15237 | -36% | -63% | 17% of 15624 | +99% |
| yes | 5452 | 5445 | -19% | -12% | 5411 | -32% | -43% | 5321 | -35% | -59% | 23% of 5445 | +17604% |
