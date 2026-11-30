# Coin tracker

Updated 2026-11-30 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 927 (each once, at first sight)
- Scam filter: 594 pass, 333 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 75 | 64 | -21% | -19% | 35 | -31% | -19% | 0 | - | - | 27% of 66 | +54% |
| jup_trend | 641 | 595 | -1% | -0% | 386 | -4% | -1% | 0 | - | - | 1% of 595 | +236088% |
| soltracker | 223 | 207 | -3% | -36% | 115 | -11% | -52% | 0 | - | - | 12% of 207 | +98% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 927 | 855 | -3% | -1% | 530 | -7% | -2% | 0 | - | - | 5% of 857 | +171968% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 333 | 310 | +4% | -0% | 196 | -2% | -1% | 0 | - | - | 9% of 310 | +464976% |
| pass | 594 | 545 | -6% | -1% | 334 | -9% | -2% | 0 | - | - | 3% of 547 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 271 | 246 | -9% | -38% | 136 | -17% | -53% | 0 | - | - | 13% of 247 | +91% |
| yes | 656 | 609 | +0% | -0% | 394 | -3% | -1% | 0 | - | - | 2% of 610 | +231296% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 286 | 260 | -7% | -33% | 144 | -15% | -49% | 0 | - | - | 15% of 262 | +90% |
| yes | 641 | 595 | -1% | -0% | 386 | -4% | -1% | 0 | - | - | 1% of 595 | +236088% |
