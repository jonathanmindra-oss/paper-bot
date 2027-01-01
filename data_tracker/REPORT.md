# Coin tracker

Updated 2027-01-01 02:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21222 (each once, at first sight)
- Scam filter: 14487 pass, 6735 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5485 | 5482 | -19% | -13% | 5445 | -32% | -44% | 5354 | -35% | -60% | 24% of 5482 | +17494% |
| soltracker | 14837 | 14816 | -19% | -50% | 14744 | -33% | -59% | 14455 | -37% | -64% | 15% of 14823 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21222 | 21194 | -19% | -44% | 21086 | -32% | -58% | 20710 | -36% | -63% | 19% of 21205 | +4590% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6735 | 6725 | -15% | -41% | 6699 | -40% | -60% | 6574 | -43% | -65% | 23% of 6729 | +13695% |
| pass | 14487 | 14469 | -20% | -44% | 14387 | -29% | -56% | 14136 | -33% | -62% | 17% of 14476 | +349% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16522 | 16498 | -21% | -51% | 16420 | -34% | -60% | 16111 | -38% | -65% | 17% of 16506 | +98% |
| yes | 4700 | 4696 | -12% | -2% | 4666 | -25% | -13% | 4599 | -28% | -23% | 25% of 4699 | +20398% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15711 | 15686 | -18% | -48% | 15615 | -32% | -58% | 15330 | -36% | -63% | 17% of 15697 | +99% |
| yes | 5485 | 5482 | -19% | -13% | 5445 | -32% | -44% | 5354 | -35% | -60% | 24% of 5482 | +17494% |
