# Coin tracker

Updated 2026-12-22 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15354 (each once, at first sight)
- Scam filter: 10767 pass, 4587 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4255 | 4254 | -17% | -5% | 4229 | -28% | -20% | 4132 | -31% | -33% | 20% of 4254 | +21604% |
| soltracker | 10128 | 10098 | -18% | -51% | 10018 | -31% | -60% | 9611 | -33% | -64% | 16% of 10105 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15354 | 15320 | -17% | -40% | 15216 | -29% | -56% | 14722 | -32% | -62% | 18% of 15331 | +6078% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4587 | 4573 | -12% | -32% | 4539 | -37% | -60% | 4376 | -39% | -65% | 23% of 4577 | +20167% |
| pass | 10767 | 10747 | -19% | -42% | 10677 | -26% | -55% | 10346 | -30% | -60% | 16% of 10754 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11504 | 11473 | -19% | -51% | 11387 | -32% | -61% | 10954 | -35% | -65% | 17% of 11481 | +104% |
| yes | 3850 | 3847 | -10% | -1% | 3829 | -22% | -7% | 3768 | -26% | -14% | 23% of 3850 | +23849% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11073 | 11040 | -17% | -48% | 10961 | -30% | -59% | 10564 | -33% | -63% | 18% of 11051 | +104% |
| yes | 4255 | 4254 | -17% | -5% | 4229 | -28% | -20% | 4132 | -31% | -33% | 20% of 4254 | +21604% |
