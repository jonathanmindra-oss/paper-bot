# Coin tracker

Updated 2027-01-01 11:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21395 (each once, at first sight)
- Scam filter: 14612 pass, 6783 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5520 | 5517 | -19% | -13% | 5502 | -32% | -44% | 5395 | -36% | -61% | 24% of 5517 | +17313% |
| soltracker | 14976 | 14951 | -19% | -50% | 14881 | -33% | -59% | 14621 | -37% | -64% | 15% of 14958 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21395 | 21363 | -18% | -44% | 21278 | -32% | -57% | 20914 | -36% | -63% | 19% of 21374 | +4549% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6783 | 6773 | -15% | -40% | 6757 | -40% | -60% | 6645 | -43% | -65% | 23% of 6777 | +13578% |
| pass | 14612 | 14590 | -20% | -44% | 14521 | -29% | -56% | 14269 | -33% | -62% | 17% of 14597 | +347% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16672 | 16645 | -20% | -51% | 16569 | -34% | -60% | 16282 | -38% | -65% | 17% of 16653 | +98% |
| yes | 4723 | 4718 | -12% | -2% | 4709 | -25% | -13% | 4632 | -28% | -23% | 25% of 4721 | +20213% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15849 | 15820 | -18% | -48% | 15750 | -32% | -58% | 15493 | -36% | -63% | 17% of 15831 | +98% |
| yes | 5520 | 5517 | -19% | -13% | 5502 | -32% | -44% | 5395 | -36% | -61% | 24% of 5517 | +17313% |
