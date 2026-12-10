# Coin tracker

Updated 2026-12-10 02:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8057 (each once, at first sight)
- Scam filter: 5908 pass, 2149 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2796 | 2787 | -13% | -1% | 2754 | -21% | -5% | 2672 | -24% | -10% | 14% of 2787 | +33130% |
| soltracker | 4206 | 4192 | -17% | -49% | 4082 | -29% | -60% | 3780 | -41% | -64% | 15% of 4195 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8057 | 8031 | -14% | -20% | 7890 | -26% | -48% | 7511 | -33% | -54% | 18% of 8038 | +11625% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2149 | 2142 | -6% | -4% | 2108 | -32% | -38% | 2006 | -34% | -52% | 22% of 2143 | +43292% |
| pass | 5908 | 5889 | -17% | -27% | 5782 | -23% | -49% | 5505 | -33% | -55% | 16% of 5895 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5213 | 5195 | -18% | -48% | 5074 | -30% | -59% | 4750 | -40% | -64% | 17% of 5199 | +100% |
| yes | 2844 | 2836 | -8% | -0% | 2816 | -17% | -3% | 2761 | -22% | -8% | 19% of 2839 | +32400% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5235 | 5218 | -15% | -40% | 5110 | -28% | -56% | 4825 | -39% | -61% | 19% of 5225 | +98% |
| yes | 2796 | 2787 | -13% | -1% | 2754 | -21% | -5% | 2672 | -24% | -10% | 14% of 2787 | +33130% |
