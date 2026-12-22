# Coin tracker

Updated 2026-12-22 00:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15147 (each once, at first sight)
- Scam filter: 10636 pass, 4511 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4212 | 4204 | -17% | -4% | 4168 | -28% | -19% | 4099 | -33% | -32% | 20% of 4204 | +21919% |
| soltracker | 9958 | 9930 | -18% | -51% | 9794 | -30% | -60% | 9448 | -33% | -64% | 16% of 9937 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15147 | 15107 | -17% | -40% | 14937 | -29% | -56% | 14530 | -32% | -61% | 18% of 15118 | +6190% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4511 | 4499 | -12% | -32% | 4446 | -37% | -60% | 4305 | -38% | -65% | 23% of 4503 | +20586% |
| pass | 10636 | 10608 | -19% | -41% | 10491 | -26% | -55% | 10225 | -30% | -60% | 16% of 10615 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11326 | 11296 | -19% | -51% | 11150 | -32% | -61% | 10784 | -34% | -65% | 17% of 11304 | +104% |
| yes | 3821 | 3811 | -10% | -1% | 3787 | -22% | -7% | 3746 | -27% | -14% | 23% of 3814 | +24112% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10909 | 10877 | -17% | -48% | 10743 | -30% | -59% | 10405 | -32% | -63% | 18% of 10888 | +104% |
| yes | 4212 | 4204 | -17% | -4% | 4168 | -28% | -19% | 4099 | -33% | -32% | 20% of 4204 | +21919% |
