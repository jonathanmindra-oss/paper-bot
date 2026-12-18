# Coin tracker

Updated 2026-12-18 17:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13235 (each once, at first sight)
- Scam filter: 9407 pass, 3828 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3858 | 3854 | -16% | -3% | 3839 | -27% | -15% | 3734 | -31% | -25% | 19% of 3854 | +23790% |
| soltracker | 8377 | 8336 | -19% | -51% | 8239 | -30% | -61% | 7857 | -36% | -65% | 16% of 8343 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13235 | 13186 | -17% | -38% | 13074 | -29% | -56% | 12592 | -34% | -61% | 18% of 13197 | +7056% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3828 | 3811 | -12% | -29% | 3769 | -39% | -60% | 3632 | -41% | -65% | 23% of 3815 | +24258% |
| pass | 9407 | 9375 | -19% | -40% | 9305 | -25% | -55% | 8960 | -31% | -60% | 16% of 9382 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9647 | 9603 | -20% | -51% | 9498 | -32% | -61% | 9091 | -37% | -65% | 17% of 9611 | +102% |
| yes | 3588 | 3583 | -9% | -1% | 3576 | -22% | -6% | 3501 | -26% | -13% | 22% of 3586 | +25531% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9351 | 9306 | -18% | -48% | 9209 | -30% | -59% | 8832 | -36% | -63% | 18% of 9317 | +102% |
| yes | 3858 | 3854 | -16% | -3% | 3839 | -27% | -15% | 3734 | -31% | -25% | 19% of 3854 | +23790% |
