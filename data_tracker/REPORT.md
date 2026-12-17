# Coin tracker

Updated 2026-12-17 11:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 12445 (each once, at first sight)
- Scam filter: 8861 pass, 3584 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3704 | 3704 | -15% | -3% | 3692 | -26% | -13% | 3594 | -30% | -22% | 19% of 3704 | +24734% |
| soltracker | 7735 | 7710 | -18% | -51% | 7626 | -30% | -61% | 7210 | -35% | -65% | 16% of 7717 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 12445 | 12416 | -16% | -36% | 12324 | -28% | -55% | 11812 | -33% | -61% | 18% of 12427 | +7481% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3584 | 3571 | -11% | -25% | 3537 | -38% | -60% | 3346 | -40% | -64% | 23% of 3575 | +25851% |
| pass | 8861 | 8845 | -19% | -39% | 8787 | -24% | -54% | 8466 | -30% | -59% | 16% of 8852 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8963 | 8937 | -19% | -51% | 8853 | -31% | -61% | 8411 | -36% | -65% | 17% of 8945 | +103% |
| yes | 3482 | 3479 | -9% | -1% | 3471 | -21% | -5% | 3401 | -25% | -12% | 22% of 3482 | +26301% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 8715 | 8686 | -17% | -47% | 8606 | -29% | -59% | 8192 | -35% | -63% | 18% of 8697 | +103% |
| yes | 3704 | 3704 | -15% | -3% | 3692 | -26% | -13% | 3594 | -30% | -22% | 19% of 3704 | +24734% |
