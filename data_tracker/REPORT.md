# Coin tracker

Updated 2026-12-17 23:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12772 (each once, at first sight)
- Scam filter: 9095 pass, 3677 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3783 | 3769 | -16% | -3% | 3731 | -26% | -13% | 3659 | -30% | -23% | 19% of 3769 | +24476% |
| soltracker | 7985 | 7947 | -18% | -51% | 7839 | -30% | -61% | 7486 | -36% | -65% | 16% of 7954 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12772 | 12717 | -17% | -37% | 12572 | -28% | -55% | 12152 | -34% | -61% | 18% of 12728 | +7335% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3677 | 3662 | -11% | -27% | 3624 | -38% | -60% | 3475 | -41% | -64% | 23% of 3666 | +25227% |
| pass | 9095 | 9055 | -19% | -39% | 8948 | -24% | -54% | 8677 | -31% | -60% | 16% of 9062 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9231 | 9191 | -20% | -51% | 9072 | -31% | -61% | 8706 | -37% | -65% | 17% of 9199 | +104% |
| yes | 3541 | 3526 | -10% | -1% | 3500 | -21% | -6% | 3446 | -25% | -12% | 22% of 3529 | +26083% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8963 | 8922 | -17% | -48% | 8815 | -29% | -59% | 8467 | -35% | -63% | 18% of 8933 | +104% |
| yes | 3783 | 3769 | -16% | -3% | 3731 | -26% | -13% | 3659 | -30% | -23% | 19% of 3769 | +24476% |
