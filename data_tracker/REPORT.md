# Coin tracker

Updated 2026-12-26 17:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18081 (each once, at first sight)
- Scam filter: 12458 pass, 5623 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4790 | 4783 | -17% | -7% | 4766 | -30% | -31% | 4676 | -34% | -45% | 22% of 4783 | +19181% |
| soltracker | 12348 | 12305 | -19% | -51% | 12203 | -32% | -60% | 11855 | -35% | -64% | 16% of 12312 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18081 | 18028 | -18% | -43% | 17912 | -31% | -57% | 17483 | -34% | -62% | 18% of 18039 | +5178% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5623 | 5596 | -13% | -39% | 5558 | -39% | -61% | 5415 | -41% | -65% | 23% of 5600 | +16489% |
| pass | 12458 | 12432 | -19% | -44% | 12354 | -27% | -56% | 12068 | -31% | -61% | 16% of 12439 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13859 | 13814 | -20% | -51% | 13708 | -33% | -61% | 13343 | -36% | -65% | 17% of 13822 | +103% |
| yes | 4222 | 4214 | -11% | -2% | 4204 | -23% | -9% | 4140 | -27% | -18% | 23% of 4217 | +21731% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13265 | 13219 | -18% | -49% | 13120 | -31% | -59% | 12781 | -34% | -63% | 17% of 13230 | +103% |
| yes | 4790 | 4783 | -17% | -7% | 4766 | -30% | -31% | 4676 | -34% | -45% | 22% of 4783 | +19181% |
