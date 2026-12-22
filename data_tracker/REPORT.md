# Coin tracker

Updated 2026-12-22 17:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15551 (each once, at first sight)
- Scam filter: 10896 pass, 4655 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4287 | 4282 | -17% | -5% | 4260 | -28% | -21% | 4159 | -32% | -34% | 20% of 4282 | +21448% |
| soltracker | 10295 | 10258 | -18% | -51% | 10151 | -31% | -60% | 9753 | -33% | -64% | 15% of 10265 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15551 | 15505 | -17% | -40% | 15378 | -29% | -56% | 14888 | -32% | -62% | 18% of 15516 | +6015% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4655 | 4636 | -12% | -34% | 4591 | -37% | -60% | 4428 | -39% | -65% | 23% of 4640 | +19940% |
| pass | 10896 | 10869 | -19% | -42% | 10787 | -26% | -55% | 10460 | -30% | -60% | 16% of 10876 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11680 | 11640 | -19% | -51% | 11527 | -32% | -61% | 11104 | -34% | -65% | 17% of 11648 | +104% |
| yes | 3871 | 3865 | -10% | -1% | 3851 | -22% | -7% | 3784 | -26% | -15% | 23% of 3868 | +23713% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11238 | 11197 | -17% | -48% | 11092 | -30% | -59% | 10703 | -32% | -63% | 17% of 11208 | +104% |
| yes | 4287 | 4282 | -17% | -5% | 4260 | -28% | -21% | 4159 | -32% | -34% | 20% of 4282 | +21448% |
