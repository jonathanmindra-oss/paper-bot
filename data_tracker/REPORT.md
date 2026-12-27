# Coin tracker

Updated 2026-12-27 04:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18374 (each once, at first sight)
- Scam filter: 12658 pass, 5716 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4860 | 4853 | -18% | -8% | 4820 | -30% | -32% | 4743 | -34% | -47% | 22% of 4853 | +18967% |
| soltracker | 12575 | 12561 | -19% | -51% | 12455 | -33% | -60% | 12071 | -35% | -64% | 16% of 12568 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18374 | 18349 | -18% | -43% | 18211 | -31% | -57% | 17759 | -34% | -62% | 18% of 18360 | +5094% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5716 | 5706 | -14% | -39% | 5666 | -39% | -61% | 5504 | -41% | -65% | 23% of 5710 | +16177% |
| pass | 12658 | 12643 | -20% | -44% | 12545 | -28% | -56% | 12255 | -31% | -61% | 16% of 12650 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14112 | 14094 | -20% | -51% | 13977 | -34% | -61% | 13572 | -37% | -65% | 17% of 14102 | +102% |
| yes | 4262 | 4255 | -11% | -2% | 4234 | -23% | -9% | 4187 | -27% | -19% | 24% of 4258 | +21577% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13488 | 13470 | -18% | -49% | 13365 | -32% | -59% | 12990 | -35% | -63% | 17% of 13481 | +102% |
| yes | 4860 | 4853 | -18% | -8% | 4820 | -30% | -32% | 4743 | -34% | -47% | 22% of 4853 | +18967% |
