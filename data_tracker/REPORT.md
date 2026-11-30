# Coin tracker

Updated 2026-11-30 16:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1133 (each once, at first sight)
- Scam filter: 735 pass, 398 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 93 | 82 | -24% | -19% | 50 | -37% | -28% | 0 | - | - | 30% of 84 | +49% |
| jup_trend | 761 | 729 | -0% | -0% | 551 | -3% | -1% | 0 | - | - | 1% of 729 | +165394% |
| soltracker | 292 | 273 | -10% | -42% | 173 | -19% | -54% | 0 | - | - | 11% of 273 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1133 | 1072 | -4% | -1% | 765 | -9% | -2% | 0 | - | - | 6% of 1074 | +119149% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 398 | 385 | +2% | -0% | 270 | -4% | -1% | 0 | - | - | 9% of 385 | +337546% |
| pass | 735 | 687 | -8% | -1% | 495 | -11% | -3% | 0 | - | - | 4% of 689 | +23% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 351 | 325 | -15% | -43% | 203 | -24% | -55% | 0 | - | - | 12% of 326 | +79% |
| yes | 782 | 747 | +0% | -0% | 562 | -3% | -1% | 0 | - | - | 3% of 748 | +162158% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 372 | 343 | -13% | -38% | 214 | -23% | -52% | 0 | - | - | 16% of 345 | +79% |
| yes | 761 | 729 | -0% | -0% | 551 | -3% | -1% | 0 | - | - | 1% of 729 | +165394% |
