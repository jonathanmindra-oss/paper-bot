# Coin tracker

Updated 2026-12-10 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8102 (each once, at first sight)
- Scam filter: 5941 pass, 2161 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2801 | 2796 | -13% | -1% | 2762 | -21% | -5% | 2675 | -24% | -10% | 14% of 2796 | +33034% |
| soltracker | 4247 | 4217 | -17% | -49% | 4106 | -29% | -59% | 3796 | -41% | -64% | 15% of 4220 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8102 | 8064 | -14% | -20% | 7921 | -26% | -48% | 7529 | -34% | -55% | 18% of 8071 | +11580% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2161 | 2151 | -6% | -4% | 2116 | -32% | -38% | 2013 | -34% | -52% | 22% of 2152 | +43129% |
| pass | 5941 | 5913 | -17% | -27% | 5805 | -23% | -49% | 5516 | -33% | -55% | 16% of 5919 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5257 | 5223 | -18% | -48% | 5098 | -30% | -59% | 4766 | -40% | -64% | 17% of 5227 | +100% |
| yes | 2845 | 2841 | -8% | -1% | 2823 | -17% | -3% | 2763 | -22% | -8% | 19% of 2844 | +32319% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5275 | 5242 | -15% | -40% | 5133 | -28% | -56% | 4840 | -39% | -61% | 19% of 5249 | +98% |
| yes | 2801 | 2796 | -13% | -1% | 2762 | -21% | -5% | 2675 | -24% | -10% | 14% of 2796 | +33034% |
