# Coin tracker

Updated 2027-01-01 02:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21237 (each once, at first sight)
- Scam filter: 14495 pass, 6742 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5486 | 5482 | -19% | -13% | 5448 | -32% | -44% | 5355 | -35% | -60% | 24% of 5482 | +17484% |
| soltracker | 14852 | 14821 | -19% | -50% | 14753 | -33% | -59% | 14455 | -37% | -64% | 15% of 14828 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21237 | 21199 | -19% | -44% | 21098 | -32% | -57% | 20711 | -36% | -63% | 19% of 21210 | +4587% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6742 | 6726 | -15% | -41% | 6702 | -40% | -60% | 6574 | -43% | -65% | 23% of 6730 | +13689% |
| pass | 14495 | 14473 | -20% | -44% | 14396 | -29% | -56% | 14137 | -33% | -62% | 17% of 14480 | +349% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16536 | 16503 | -21% | -51% | 16429 | -34% | -60% | 16111 | -38% | -65% | 17% of 16511 | +98% |
| yes | 4701 | 4696 | -12% | -2% | 4669 | -25% | -13% | 4600 | -28% | -23% | 25% of 4699 | +20385% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15725 | 15691 | -18% | -48% | 15624 | -32% | -58% | 15330 | -36% | -63% | 17% of 15702 | +99% |
| yes | 5486 | 5482 | -19% | -13% | 5448 | -32% | -44% | 5355 | -35% | -60% | 24% of 5482 | +17484% |
