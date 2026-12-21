# Coin tracker

Updated 2026-12-21 17:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14915 (each once, at first sight)
- Scam filter: 10476 pass, 4439 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4164 | 4157 | -17% | -4% | 4136 | -28% | -18% | 4060 | -32% | -30% | 20% of 4157 | +22088% |
| soltracker | 9771 | 9738 | -18% | -51% | 9642 | -30% | -60% | 9294 | -33% | -64% | 16% of 9745 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14915 | 14871 | -17% | -39% | 14757 | -29% | -56% | 14339 | -32% | -61% | 18% of 14882 | +6264% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4439 | 4423 | -12% | -32% | 4386 | -37% | -60% | 4232 | -38% | -65% | 23% of 4427 | +20866% |
| pass | 10476 | 10448 | -19% | -41% | 10371 | -26% | -55% | 10107 | -30% | -60% | 16% of 10455 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11127 | 11089 | -19% | -51% | 10987 | -31% | -61% | 10617 | -34% | -65% | 17% of 11097 | +104% |
| yes | 3788 | 3782 | -10% | -1% | 3770 | -22% | -7% | 3722 | -27% | -14% | 23% of 3785 | +24221% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10725 | 10688 | -17% | -48% | 10595 | -30% | -59% | 10253 | -32% | -63% | 18% of 10699 | +104% |
| yes | 4164 | 4157 | -17% | -4% | 4136 | -28% | -18% | 4060 | -32% | -30% | 20% of 4157 | +22088% |
