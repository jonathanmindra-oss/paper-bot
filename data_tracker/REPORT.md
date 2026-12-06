# Coin tracker

Updated 2026-12-06 09:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5880 (each once, at first sight)
- Scam filter: 4251 pass, 1629 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1031 | 1022 | -8% | -8% | 988 | -33% | -32% | 852 | -39% | -48% | 35% of 1026 | +66% |
| jup_trend | 2264 | 2260 | -10% | -1% | 2241 | -16% | -3% | 2121 | -20% | -6% | 11% of 2260 | +40697% |
| soltracker | 2734 | 2716 | -15% | -50% | 2652 | -26% | -59% | 2360 | -38% | -64% | 14% of 2719 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5880 | 5849 | -12% | -11% | 5738 | -22% | -37% | 5202 | -30% | -51% | 16% of 5856 | +15952% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1629 | 1616 | -5% | -2% | 1587 | -28% | -18% | 1439 | -30% | -33% | 18% of 1617 | +57456% |
| pass | 4251 | 4233 | -15% | -18% | 4151 | -20% | -42% | 3763 | -30% | -52% | 16% of 4239 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3464 | 3442 | -16% | -47% | 3356 | -28% | -59% | 2970 | -40% | -64% | 17% of 3446 | +106% |
| yes | 2416 | 2407 | -7% | -0% | 2382 | -14% | -3% | 2232 | -18% | -6% | 16% of 2410 | +38290% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3602 | 3575 | -14% | -40% | 3483 | -26% | -56% | 3067 | -37% | -61% | 20% of 3582 | +104% |
| yes | 2264 | 2260 | -10% | -1% | 2241 | -16% | -3% | 2121 | -20% | -6% | 11% of 2260 | +40697% |
