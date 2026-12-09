# Coin tracker

Updated 2026-12-09 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7697 (each once, at first sight)
- Scam filter: 5637 pass, 2060 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2708 | 2705 | -12% | -1% | 2689 | -20% | -5% | 2568 | -22% | -9% | 14% of 2705 | +33930% |
| soltracker | 3929 | 3904 | -17% | -49% | 3842 | -29% | -59% | 3485 | -40% | -63% | 15% of 3907 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7697 | 7665 | -14% | -18% | 7588 | -25% | -46% | 7117 | -32% | -54% | 18% of 7672 | +12084% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2060 | 2053 | -6% | -3% | 2030 | -32% | -35% | 1910 | -33% | -49% | 21% of 2054 | +44950% |
| pass | 5637 | 5612 | -17% | -25% | 5558 | -23% | -48% | 5207 | -32% | -54% | 16% of 5618 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4908 | 4882 | -18% | -47% | 4816 | -30% | -59% | 4432 | -40% | -63% | 17% of 4886 | +100% |
| yes | 2789 | 2783 | -8% | -0% | 2772 | -17% | -3% | 2685 | -21% | -7% | 19% of 2786 | +32913% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4975 | 4946 | -15% | -40% | 4885 | -29% | -56% | 4535 | -38% | -61% | 20% of 4953 | +98% |
| yes | 2708 | 2705 | -12% | -1% | 2689 | -20% | -5% | 2568 | -22% | -9% | 14% of 2705 | +33930% |
