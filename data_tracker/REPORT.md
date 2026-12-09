# Coin tracker

Updated 2026-12-09 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 7842 (each once, at first sight)
- Scam filter: 5749 pass, 2093 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2739 | 2730 | -13% | -1% | 2708 | -20% | -5% | 2607 | -23% | -10% | 14% of 2730 | +33692% |
| soltracker | 4044 | 4015 | -17% | -49% | 3916 | -28% | -59% | 3593 | -40% | -63% | 15% of 4018 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 7842 | 7800 | -14% | -19% | 7680 | -25% | -47% | 7263 | -33% | -54% | 18% of 7807 | +11941% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2093 | 2082 | -7% | -3% | 2056 | -32% | -37% | 1944 | -33% | -50% | 22% of 2083 | +44383% |
| pass | 5749 | 5718 | -17% | -26% | 5624 | -22% | -48% | 5319 | -33% | -54% | 16% of 5724 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5033 | 5001 | -18% | -47% | 4894 | -30% | -59% | 4550 | -40% | -63% | 17% of 5005 | +101% |
| yes | 2809 | 2799 | -8% | -0% | 2786 | -17% | -3% | 2713 | -21% | -8% | 19% of 2802 | +32748% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 26 | +33% |
| no | 5077 | 5044 | -15% | -40% | 4958 | -28% | -56% | 4642 | -38% | -61% | 20% of 5051 | +99% |
| yes | 2739 | 2730 | -13% | -1% | 2708 | -20% | -5% | 2607 | -23% | -10% | 14% of 2730 | +33692% |
