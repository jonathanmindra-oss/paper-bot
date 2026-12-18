# Coin tracker

Updated 2026-12-18 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13083 (each once, at first sight)
- Scam filter: 9310 pass, 3773 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3839 | 3837 | -16% | -3% | 3815 | -27% | -15% | 3704 | -31% | -24% | 19% of 3837 | +23938% |
| soltracker | 8244 | 8226 | -19% | -51% | 8127 | -30% | -61% | 7730 | -36% | -65% | 16% of 8233 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13083 | 13059 | -17% | -38% | 12941 | -29% | -56% | 12436 | -34% | -61% | 18% of 13070 | +7127% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3773 | 3766 | -12% | -29% | 3726 | -39% | -60% | 3580 | -41% | -65% | 23% of 3770 | +24538% |
| pass | 9310 | 9293 | -19% | -40% | 9215 | -25% | -55% | 8856 | -31% | -60% | 16% of 9300 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9504 | 9483 | -20% | -51% | 9379 | -32% | -61% | 8957 | -37% | -65% | 17% of 9491 | +103% |
| yes | 3579 | 3576 | -9% | -1% | 3562 | -22% | -6% | 3479 | -26% | -12% | 22% of 3579 | +25630% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9218 | 9196 | -18% | -48% | 9100 | -30% | -59% | 8706 | -36% | -63% | 18% of 9207 | +102% |
| yes | 3839 | 3837 | -16% | -3% | 3815 | -27% | -15% | 3704 | -31% | -24% | 19% of 3837 | +23938% |
