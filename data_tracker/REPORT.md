# Coin tracker

Updated 2027-01-01 02:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21244 (each once, at first sight)
- Scam filter: 14499 pass, 6745 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5487 | 5484 | -19% | -13% | 5450 | -32% | -44% | 5357 | -35% | -60% | 24% of 5484 | +17478% |
| soltracker | 14858 | 14830 | -19% | -50% | 14753 | -33% | -59% | 14468 | -37% | -64% | 15% of 14837 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21244 | 21210 | -19% | -44% | 21100 | -32% | -57% | 20726 | -36% | -63% | 19% of 21221 | +4587% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6745 | 6731 | -15% | -41% | 6702 | -40% | -60% | 6578 | -43% | -65% | 23% of 6735 | +13689% |
| pass | 14499 | 14479 | -20% | -44% | 14398 | -29% | -56% | 14148 | -33% | -62% | 17% of 14486 | +349% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16543 | 16514 | -21% | -51% | 16429 | -34% | -60% | 16123 | -39% | -65% | 17% of 16522 | +98% |
| yes | 4701 | 4696 | -12% | -2% | 4671 | -25% | -13% | 4603 | -28% | -23% | 25% of 4699 | +20377% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15731 | 15700 | -18% | -48% | 15624 | -32% | -58% | 15343 | -36% | -63% | 17% of 15711 | +99% |
| yes | 5487 | 5484 | -19% | -13% | 5450 | -32% | -44% | 5357 | -35% | -60% | 24% of 5484 | +17478% |
