# Coin tracker

Updated 2026-12-22 01:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15181 (each once, at first sight)
- Scam filter: 10659 pass, 4522 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4222 | 4212 | -17% | -4% | 4173 | -28% | -19% | 4101 | -31% | -32% | 20% of 4212 | +21892% |
| soltracker | 9984 | 9951 | -18% | -51% | 9823 | -30% | -60% | 9476 | -33% | -64% | 16% of 9958 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15181 | 15136 | -17% | -40% | 14971 | -29% | -56% | 14560 | -32% | -61% | 18% of 15147 | +6176% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4522 | 4507 | -12% | -32% | 4454 | -37% | -60% | 4320 | -38% | -65% | 23% of 4511 | +20549% |
| pass | 10659 | 10629 | -19% | -41% | 10517 | -26% | -55% | 10240 | -29% | -60% | 16% of 10636 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11352 | 11318 | -19% | -51% | 11181 | -32% | -61% | 10812 | -34% | -65% | 17% of 11326 | +104% |
| yes | 3829 | 3818 | -10% | -1% | 3790 | -22% | -7% | 3748 | -26% | -14% | 23% of 3821 | +24093% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10933 | 10898 | -17% | -48% | 10772 | -30% | -59% | 10433 | -32% | -63% | 18% of 10909 | +104% |
| yes | 4222 | 4212 | -17% | -4% | 4173 | -28% | -19% | 4101 | -31% | -32% | 20% of 4212 | +21892% |
