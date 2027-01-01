# Coin tracker

Updated 2027-01-01 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21457 (each once, at first sight)
- Scam filter: 14661 pass, 6796 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5530 | 5526 | -19% | -13% | 5513 | -32% | -45% | 5411 | -36% | -61% | 24% of 5526 | +17279% |
| soltracker | 15029 | 14998 | -19% | -50% | 14931 | -33% | -59% | 14674 | -37% | -64% | 15% of 15005 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21457 | 21418 | -18% | -44% | 21339 | -32% | -57% | 20983 | -36% | -63% | 19% of 21429 | +4536% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6796 | 6786 | -15% | -40% | 6769 | -40% | -60% | 6672 | -43% | -65% | 23% of 6790 | +13554% |
| pass | 14661 | 14632 | -20% | -44% | 14570 | -29% | -56% | 14311 | -33% | -62% | 17% of 14639 | +346% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16730 | 16696 | -20% | -51% | 16625 | -34% | -60% | 16340 | -39% | -65% | 17% of 16704 | +98% |
| yes | 4727 | 4722 | -12% | -2% | 4714 | -25% | -13% | 4643 | -28% | -24% | 25% of 4725 | +20191% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15901 | 15866 | -18% | -48% | 15800 | -32% | -58% | 15546 | -36% | -63% | 17% of 15877 | +98% |
| yes | 5530 | 5526 | -19% | -13% | 5513 | -32% | -45% | 5411 | -36% | -61% | 24% of 5526 | +17279% |
