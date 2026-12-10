# Coin tracker

Updated 2026-12-10 00:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7979 (each once, at first sight)
- Scam filter: 5851 pass, 2128 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2776 | 2770 | -13% | -1% | 2735 | -20% | -5% | 2652 | -23% | -10% | 14% of 2770 | +33360% |
| soltracker | 4146 | 4133 | -16% | -49% | 4042 | -29% | -60% | 3720 | -40% | -64% | 15% of 4136 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7979 | 7956 | -14% | -20% | 7832 | -26% | -48% | 7431 | -33% | -54% | 18% of 7963 | +11711% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2128 | 2124 | -6% | -4% | 2092 | -32% | -38% | 1982 | -33% | -51% | 22% of 2125 | +43622% |
| pass | 5851 | 5832 | -17% | -27% | 5740 | -23% | -49% | 5449 | -33% | -55% | 16% of 5838 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5148 | 5129 | -17% | -47% | 5028 | -30% | -59% | 4684 | -40% | -64% | 17% of 5133 | +100% |
| yes | 2831 | 2827 | -8% | -0% | 2804 | -17% | -3% | 2747 | -21% | -8% | 19% of 2830 | +32538% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5177 | 5160 | -15% | -40% | 5071 | -28% | -56% | 4765 | -39% | -61% | 20% of 5167 | +99% |
| yes | 2776 | 2770 | -13% | -1% | 2735 | -20% | -5% | 2652 | -23% | -10% | 14% of 2770 | +33360% |
