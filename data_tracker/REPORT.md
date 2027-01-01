# Coin tracker

Updated 2027-01-01 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21265 (each once, at first sight)
- Scam filter: 14510 pass, 6755 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5494 | 5489 | -19% | -13% | 5460 | -32% | -44% | 5363 | -36% | -60% | 24% of 5489 | +17446% |
| soltracker | 14872 | 14858 | -19% | -50% | 14778 | -33% | -59% | 14489 | -37% | -64% | 15% of 14865 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21265 | 21242 | -19% | -44% | 21135 | -32% | -58% | 20753 | -36% | -63% | 19% of 21253 | +4579% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6755 | 6747 | -15% | -40% | 6709 | -40% | -60% | 6585 | -43% | -65% | 23% of 6751 | +13675% |
| pass | 14510 | 14495 | -20% | -44% | 14426 | -29% | -56% | 14168 | -33% | -62% | 17% of 14502 | +348% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16560 | 16543 | -20% | -51% | 16455 | -34% | -60% | 16144 | -38% | -65% | 17% of 16551 | +98% |
| yes | 4705 | 4699 | -12% | -2% | 4680 | -25% | -13% | 4609 | -28% | -23% | 25% of 4702 | +20338% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15745 | 15727 | -18% | -48% | 15649 | -32% | -58% | 15364 | -36% | -63% | 17% of 15738 | +98% |
| yes | 5494 | 5489 | -19% | -13% | 5460 | -32% | -44% | 5363 | -36% | -60% | 24% of 5489 | +17446% |
