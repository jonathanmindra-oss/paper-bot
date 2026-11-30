# Coin tracker

Updated 2026-11-30 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 1334 (each once, at first sight)
- Scam filter: 875 pass, 459 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 113 | 102 | -27% | -20% | 79 | -43% | -50% | 0 | - | - | 30% of 104 | +52% |
| jup_trend | 861 | 819 | -2% | -0% | 681 | -4% | -1% | 0 | - | - | 2% of 819 | +133823% |
| soltracker | 382 | 356 | -17% | -48% | 248 | -28% | -58% | 0 | - | - | 11% of 356 | +86% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 1334 | 1259 | -8% | -1% | 996 | -13% | -3% | 0 | - | - | 6% of 1261 | +91524% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 459 | 438 | +1% | -0% | 358 | -10% | -1% | 0 | - | - | 9% of 438 | +254588% |
| pass | 875 | 821 | -12% | -2% | 638 | -15% | -4% | 0 | - | - | 5% of 823 | +24% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 455 | 423 | -21% | -49% | 299 | -32% | -59% | 0 | - | - | 12% of 424 | +78% |
| yes | 879 | 836 | -1% | -0% | 697 | -5% | -1% | 0 | - | - | 4% of 837 | +130753% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 473 | 440 | -18% | -43% | 315 | -32% | -58% | 0 | - | - | 15% of 442 | +79% |
| yes | 861 | 819 | -2% | -0% | 681 | -4% | -1% | 0 | - | - | 2% of 819 | +133823% |
