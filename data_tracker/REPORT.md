# Coin tracker

Updated 2026-12-21 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14946 (each once, at first sight)
- Scam filter: 10496 pass, 4450 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4168 | 4163 | -17% | -4% | 4138 | -28% | -18% | 4065 | -32% | -30% | 20% of 4163 | +22077% |
| soltracker | 9799 | 9764 | -18% | -51% | 9655 | -30% | -60% | 9305 | -32% | -64% | 16% of 9771 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14946 | 14903 | -17% | -39% | 14772 | -29% | -56% | 14355 | -32% | -61% | 18% of 14914 | +6258% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4450 | 4435 | -11% | -32% | 4389 | -37% | -60% | 4235 | -38% | -65% | 23% of 4439 | +20852% |
| pass | 10496 | 10468 | -19% | -41% | 10383 | -26% | -55% | 10120 | -30% | -60% | 16% of 10475 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11156 | 11118 | -19% | -51% | 11001 | -31% | -61% | 10632 | -34% | -65% | 17% of 11126 | +104% |
| yes | 3790 | 3785 | -10% | -1% | 3771 | -22% | -7% | 3723 | -27% | -14% | 23% of 3788 | +24214% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10752 | 10714 | -17% | -48% | 10608 | -30% | -59% | 10264 | -32% | -63% | 18% of 10725 | +104% |
| yes | 4168 | 4163 | -17% | -4% | 4138 | -28% | -18% | 4065 | -32% | -30% | 20% of 4163 | +22077% |
