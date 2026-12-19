# Coin tracker

Updated 2026-12-19 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13704 (each once, at first sight)
- Scam filter: 9698 pass, 4006 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3951 | 3946 | -15% | -3% | 3938 | -27% | -15% | 3853 | -32% | -27% | 19% of 3946 | +23194% |
| soltracker | 8759 | 8729 | -19% | -51% | 8662 | -31% | -60% | 8339 | -36% | -64% | 16% of 8736 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13704 | 13665 | -17% | -38% | 13591 | -29% | -56% | 13188 | -35% | -61% | 18% of 13676 | +6792% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4006 | 3992 | -12% | -30% | 3959 | -39% | -60% | 3812 | -42% | -65% | 23% of 3996 | +23100% |
| pass | 9698 | 9673 | -19% | -40% | 9632 | -25% | -55% | 9376 | -32% | -60% | 16% of 9680 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10050 | 10016 | -20% | -51% | 9948 | -32% | -61% | 9606 | -38% | -65% | 17% of 10024 | +103% |
| yes | 3654 | 3649 | -9% | -1% | 3643 | -22% | -6% | 3582 | -26% | -13% | 22% of 3652 | +25063% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9727 | 9693 | -18% | -48% | 9627 | -30% | -59% | 9309 | -36% | -63% | 18% of 9704 | +103% |
| yes | 3951 | 3946 | -15% | -3% | 3938 | -27% | -15% | 3853 | -32% | -27% | 19% of 3946 | +23194% |
