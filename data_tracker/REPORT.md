# Coin tracker

Updated 2026-12-24 16:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16869 (each once, at first sight)
- Scam filter: 11700 pass, 5169 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4558 | 4556 | -17% | -6% | 4528 | -29% | -26% | 4431 | -32% | -40% | 21% of 4556 | +20185% |
| soltracker | 11354 | 11327 | -18% | -51% | 11243 | -31% | -60% | 10805 | -33% | -64% | 16% of 11334 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16869 | 16836 | -17% | -42% | 16725 | -30% | -57% | 16195 | -33% | -62% | 18% of 16847 | +5540% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5169 | 5157 | -13% | -37% | 5105 | -38% | -60% | 4891 | -40% | -65% | 23% of 5161 | +17943% |
| pass | 11700 | 11679 | -19% | -43% | 11620 | -26% | -56% | 11304 | -30% | -61% | 16% of 11686 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12810 | 12781 | -19% | -51% | 12689 | -32% | -61% | 12226 | -35% | -65% | 17% of 12789 | +105% |
| yes | 4059 | 4055 | -10% | -2% | 4036 | -23% | -8% | 3969 | -26% | -17% | 23% of 4058 | +22631% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12285 | 12254 | -17% | -49% | 12171 | -30% | -59% | 11738 | -33% | -63% | 17% of 12265 | +104% |
| yes | 4558 | 4556 | -17% | -6% | 4528 | -29% | -26% | 4431 | -32% | -40% | 21% of 4556 | +20185% |
