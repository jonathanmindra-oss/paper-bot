# Coin tracker

Updated 2026-12-23 03:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15892 (each once, at first sight)
- Scam filter: 11104 pass, 4788 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4375 | 4369 | -17% | -5% | 4317 | -28% | -22% | 4229 | -32% | -36% | 21% of 4369 | +21166% |
| soltracker | 10553 | 10518 | -18% | -51% | 10393 | -30% | -60% | 10019 | -33% | -64% | 16% of 10525 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15892 | 15847 | -17% | -41% | 15673 | -29% | -56% | 15217 | -33% | -62% | 18% of 15858 | +5905% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4788 | 4770 | -13% | -36% | 4697 | -37% | -60% | 4540 | -39% | -65% | 23% of 4774 | +19493% |
| pass | 11104 | 11077 | -19% | -42% | 10976 | -25% | -55% | 10677 | -30% | -61% | 16% of 11084 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11953 | 11915 | -19% | -51% | 11782 | -31% | -61% | 11388 | -35% | -65% | 17% of 11923 | +105% |
| yes | 3939 | 3932 | -10% | -1% | 3891 | -22% | -7% | 3829 | -26% | -15% | 23% of 3935 | +23471% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11491 | 11452 | -17% | -48% | 11330 | -29% | -59% | 10962 | -33% | -63% | 17% of 11463 | +105% |
| yes | 4375 | 4369 | -17% | -5% | 4317 | -28% | -22% | 4229 | -32% | -36% | 21% of 4369 | +21166% |
