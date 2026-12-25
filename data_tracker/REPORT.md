# Coin tracker

Updated 2026-12-25 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 17146 (each once, at first sight)
- Scam filter: 11872 pass, 5274 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4618 | 4613 | -17% | -6% | 4582 | -29% | -27% | 4499 | -33% | -42% | 21% of 4613 | +19947% |
| soltracker | 11572 | 11545 | -18% | -51% | 11447 | -31% | -60% | 11086 | -34% | -64% | 16% of 11552 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 17146 | 17110 | -17% | -42% | 16982 | -30% | -57% | 16541 | -33% | -62% | 18% of 17121 | +5457% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5274 | 5256 | -13% | -38% | 5212 | -39% | -61% | 5032 | -40% | -65% | 23% of 5260 | +17577% |
| pass | 11872 | 11854 | -19% | -44% | 11770 | -26% | -56% | 11509 | -30% | -61% | 16% of 11861 | +89% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 13047 | 13018 | -19% | -51% | 12910 | -33% | -61% | 12524 | -35% | -65% | 17% of 13026 | +104% |
| yes | 4099 | 4092 | -11% | -2% | 4072 | -23% | -8% | 4017 | -26% | -17% | 23% of 4095 | +22432% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 12502 | 12471 | -17% | -49% | 12374 | -31% | -59% | 12016 | -33% | -63% | 17% of 12482 | +104% |
| yes | 4618 | 4613 | -17% | -6% | 4582 | -29% | -27% | 4499 | -33% | -42% | 21% of 4613 | +19947% |
