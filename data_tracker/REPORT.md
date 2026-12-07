# Coin tracker

Updated 2026-12-07 09:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6555 (each once, at first sight)
- Scam filter: 4766 pass, 1789 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1213 | 1190 | -9% | -7% | 1142 | -34% | -34% | 1027 | -40% | -49% | 36% of 1194 | +67% |
| jup_trend | 2407 | 2402 | -11% | -1% | 2382 | -16% | -3% | 2265 | -20% | -7% | 12% of 2402 | +38294% |
| soltracker | 3100 | 3086 | -15% | -49% | 3015 | -28% | -60% | 2732 | -39% | -64% | 15% of 3089 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6555 | 6514 | -12% | -13% | 6376 | -24% | -42% | 5875 | -31% | -52% | 17% of 6521 | +14366% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1789 | 1782 | -5% | -2% | 1762 | -31% | -25% | 1629 | -32% | -39% | 20% of 1783 | +51767% |
| pass | 4766 | 4732 | -15% | -20% | 4614 | -21% | -45% | 4246 | -31% | -53% | 17% of 4738 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3977 | 3949 | -16% | -47% | 3845 | -29% | -59% | 3461 | -40% | -64% | 17% of 3953 | +105% |
| yes | 2578 | 2565 | -7% | -0% | 2531 | -15% | -3% | 2414 | -19% | -6% | 18% of 2568 | +36040% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4134 | 4098 | -13% | -39% | 3980 | -28% | -56% | 3596 | -38% | -61% | 21% of 4105 | +102% |
| yes | 2407 | 2402 | -11% | -1% | 2382 | -16% | -3% | 2265 | -20% | -7% | 12% of 2402 | +38294% |
