# Coin tracker

Updated 2027-01-01 14:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21443 (each once, at first sight)
- Scam filter: 14651 pass, 6792 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5529 | 5521 | -19% | -13% | 5511 | -32% | -44% | 5410 | -36% | -61% | 24% of 5521 | +17286% |
| soltracker | 15016 | 14994 | -19% | -50% | 14920 | -33% | -59% | 14663 | -37% | -64% | 15% of 15001 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21443 | 21410 | -18% | -43% | 21326 | -32% | -57% | 20971 | -36% | -63% | 19% of 21421 | +4539% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6792 | 6784 | -15% | -40% | 6766 | -40% | -60% | 6668 | -43% | -65% | 23% of 6788 | +13560% |
| pass | 14651 | 14626 | -20% | -44% | 14560 | -29% | -56% | 14303 | -33% | -61% | 17% of 14633 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16717 | 16690 | -20% | -51% | 16613 | -34% | -60% | 16329 | -38% | -65% | 17% of 16698 | +98% |
| yes | 4726 | 4720 | -12% | -2% | 4713 | -25% | -13% | 4642 | -28% | -24% | 25% of 4723 | +20196% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15888 | 15863 | -18% | -48% | 15789 | -32% | -58% | 15535 | -36% | -63% | 17% of 15874 | +98% |
| yes | 5529 | 5521 | -19% | -13% | 5511 | -32% | -44% | 5410 | -36% | -61% | 24% of 5521 | +17286% |
