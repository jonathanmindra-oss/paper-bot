# Coin tracker

Updated 2027-01-01 03:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21245 (each once, at first sight)
- Scam filter: 14500 pass, 6745 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5488 | 5485 | -19% | -13% | 5452 | -32% | -44% | 5357 | -35% | -60% | 24% of 5485 | +17472% |
| soltracker | 14858 | 14830 | -19% | -50% | 14760 | -33% | -59% | 14475 | -37% | -64% | 15% of 14837 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21245 | 21211 | -19% | -44% | 21109 | -32% | -57% | 20733 | -36% | -63% | 19% of 21222 | +4585% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6745 | 6731 | -15% | -41% | 6702 | -40% | -60% | 6581 | -43% | -65% | 23% of 6735 | +13689% |
| pass | 14500 | 14480 | -20% | -44% | 14407 | -29% | -56% | 14152 | -33% | -62% | 17% of 14487 | +349% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16543 | 16514 | -21% | -51% | 16436 | -34% | -60% | 16129 | -39% | -65% | 17% of 16522 | +98% |
| yes | 4702 | 4697 | -12% | -2% | 4673 | -25% | -13% | 4604 | -28% | -23% | 25% of 4700 | +20368% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15731 | 15700 | -18% | -48% | 15631 | -32% | -58% | 15350 | -36% | -63% | 17% of 15711 | +99% |
| yes | 5488 | 5485 | -19% | -13% | 5452 | -32% | -44% | 5357 | -35% | -60% | 24% of 5485 | +17472% |
