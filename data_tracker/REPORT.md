# Coin tracker

Updated 2026-12-22 17:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15591 (each once, at first sight)
- Scam filter: 10918 pass, 4673 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4292 | 4286 | -17% | -5% | 4264 | -28% | -21% | 4165 | -32% | -34% | 20% of 4286 | +21427% |
| soltracker | 10331 | 10288 | -18% | -51% | 10172 | -30% | -60% | 9776 | -33% | -64% | 15% of 10295 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15591 | 15539 | -17% | -40% | 15402 | -29% | -56% | 14917 | -32% | -62% | 18% of 15550 | +6007% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4673 | 4651 | -12% | -34% | 4596 | -37% | -60% | 4437 | -39% | -65% | 23% of 4655 | +19918% |
| pass | 10918 | 10888 | -19% | -42% | 10806 | -25% | -55% | 10480 | -30% | -60% | 16% of 10895 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11718 | 11672 | -19% | -51% | 11549 | -31% | -61% | 11131 | -34% | -65% | 17% of 11680 | +105% |
| yes | 3873 | 3867 | -10% | -1% | 3853 | -22% | -7% | 3786 | -26% | -15% | 23% of 3870 | +23701% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11273 | 11227 | -17% | -48% | 11112 | -29% | -59% | 10726 | -32% | -63% | 17% of 11238 | +105% |
| yes | 4292 | 4286 | -17% | -5% | 4264 | -28% | -21% | 4165 | -32% | -34% | 20% of 4286 | +21427% |
