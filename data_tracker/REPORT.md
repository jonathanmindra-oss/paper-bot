# Coin tracker

Updated 2026-12-22 12:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15420 (each once, at first sight)
- Scam filter: 10816 pass, 4604 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4266 | 4262 | -17% | -5% | 4248 | -28% | -21% | 4138 | -31% | -33% | 20% of 4262 | +21508% |
| soltracker | 10184 | 10161 | -18% | -51% | 10066 | -31% | -60% | 9656 | -33% | -64% | 16% of 10168 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15420 | 15389 | -17% | -40% | 15282 | -29% | -56% | 14773 | -32% | -62% | 18% of 15400 | +6053% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4604 | 4593 | -12% | -32% | 4559 | -37% | -60% | 4390 | -38% | -65% | 23% of 4597 | +20080% |
| pass | 10816 | 10796 | -19% | -42% | 10723 | -26% | -55% | 10383 | -30% | -60% | 16% of 10803 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11562 | 11537 | -19% | -51% | 11440 | -32% | -61% | 11002 | -34% | -65% | 17% of 11545 | +104% |
| yes | 3858 | 3852 | -10% | -1% | 3842 | -22% | -7% | 3771 | -26% | -14% | 23% of 3855 | +23769% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11128 | 11101 | -17% | -48% | 11008 | -30% | -59% | 10609 | -33% | -63% | 17% of 11112 | +104% |
| yes | 4266 | 4262 | -17% | -5% | 4248 | -28% | -21% | 4138 | -31% | -33% | 20% of 4262 | +21508% |
