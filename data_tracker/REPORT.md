# Coin tracker

Updated 2026-12-09 15:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7744 (each once, at first sight)
- Scam filter: 5675 pass, 2069 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2715 | 2710 | -12% | -1% | 2693 | -20% | -5% | 2581 | -22% | -9% | 14% of 2710 | +33880% |
| soltracker | 3969 | 3946 | -17% | -49% | 3868 | -29% | -59% | 3527 | -40% | -63% | 15% of 3949 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7744 | 7712 | -14% | -19% | 7618 | -26% | -47% | 7171 | -32% | -54% | 18% of 7719 | +12037% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2069 | 2063 | -6% | -3% | 2039 | -32% | -37% | 1926 | -32% | -50% | 21% of 2064 | +44753% |
| pass | 5675 | 5649 | -17% | -26% | 5579 | -23% | -48% | 5245 | -32% | -54% | 16% of 5655 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4952 | 4926 | -17% | -47% | 4843 | -30% | -59% | 4477 | -40% | -63% | 17% of 4930 | +100% |
| yes | 2792 | 2786 | -8% | -0% | 2775 | -17% | -3% | 2694 | -21% | -7% | 19% of 2789 | +32878% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 5015 | 4988 | -15% | -40% | 4911 | -29% | -56% | 4576 | -38% | -61% | 20% of 4995 | +98% |
| yes | 2715 | 2710 | -12% | -1% | 2693 | -20% | -5% | 2581 | -22% | -9% | 14% of 2710 | +33880% |
