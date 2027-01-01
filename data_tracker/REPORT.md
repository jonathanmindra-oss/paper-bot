# Coin tracker

Updated 2027-01-01 12:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21408 (each once, at first sight)
- Scam filter: 14623 pass, 6785 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5520 | 5519 | -19% | -13% | 5504 | -32% | -44% | 5400 | -36% | -61% | 24% of 5519 | +17307% |
| soltracker | 14989 | 14969 | -19% | -50% | 14890 | -33% | -59% | 14627 | -37% | -64% | 15% of 14976 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21408 | 21383 | -18% | -44% | 21289 | -32% | -57% | 20925 | -36% | -63% | 19% of 21394 | +4547% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6785 | 6779 | -15% | -40% | 6760 | -40% | -60% | 6649 | -43% | -65% | 23% of 6783 | +13572% |
| pass | 14623 | 14604 | -20% | -44% | 14529 | -29% | -56% | 14276 | -33% | -62% | 17% of 14611 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16685 | 16663 | -20% | -51% | 16579 | -34% | -60% | 16289 | -38% | -65% | 17% of 16671 | +98% |
| yes | 4723 | 4720 | -12% | -2% | 4710 | -25% | -13% | 4636 | -28% | -23% | 25% of 4723 | +20209% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15862 | 15838 | -18% | -48% | 15759 | -32% | -58% | 15499 | -36% | -63% | 17% of 15849 | +98% |
| yes | 5520 | 5519 | -19% | -13% | 5504 | -32% | -44% | 5400 | -36% | -61% | 24% of 5519 | +17307% |
