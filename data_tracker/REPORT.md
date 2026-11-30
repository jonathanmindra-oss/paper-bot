# Coin tracker

Updated 2026-11-30 16:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1140 (each once, at first sight)
- Scam filter: 740 pass, 400 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 94 | 86 | -24% | -19% | 51 | -38% | -30% | 0 | - | - | 28% of 88 | +52% |
| jup_trend | 768 | 738 | -1% | -0% | 563 | -3% | -1% | 0 | - | - | 1% of 738 | +161869% |
| soltracker | 292 | 279 | -10% | -42% | 173 | -19% | -54% | 0 | - | - | 11% of 279 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1140 | 1090 | -5% | -1% | 778 | -9% | -2% | 0 | - | - | 6% of 1092 | +117158% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 400 | 389 | +2% | -0% | 276 | -4% | -1% | 0 | - | - | 9% of 389 | +330208% |
| pass | 740 | 701 | -8% | -1% | 502 | -11% | -3% | 0 | - | - | 4% of 703 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 352 | 333 | -15% | -43% | 205 | -24% | -55% | 0 | - | - | 12% of 334 | +80% |
| yes | 788 | 757 | -0% | -0% | 573 | -3% | -1% | 0 | - | - | 3% of 758 | +159045% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 372 | 352 | -13% | -38% | 215 | -23% | -53% | 0 | - | - | 16% of 354 | +79% |
| yes | 768 | 738 | -1% | -0% | 563 | -3% | -1% | 0 | - | - | 1% of 738 | +161869% |
