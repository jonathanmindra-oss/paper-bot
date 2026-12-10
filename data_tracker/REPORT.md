# Coin tracker

Updated 2026-12-10 03:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8090 (each once, at first sight)
- Scam filter: 5931 pass, 2159 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2800 | 2796 | -13% | -1% | 2757 | -21% | -5% | 2675 | -24% | -10% | 14% of 2796 | +33094% |
| soltracker | 4236 | 4203 | -17% | -49% | 4093 | -29% | -59% | 3796 | -41% | -64% | 15% of 4206 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8090 | 8050 | -14% | -20% | 7904 | -26% | -48% | 7529 | -34% | -55% | 18% of 8057 | +11604% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2159 | 2148 | -6% | -4% | 2114 | -32% | -38% | 2013 | -34% | -52% | 22% of 2149 | +43169% |
| pass | 5931 | 5902 | -17% | -27% | 5790 | -23% | -49% | 5516 | -33% | -55% | 16% of 5908 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5245 | 5209 | -18% | -48% | 5085 | -30% | -59% | 4766 | -40% | -64% | 17% of 5213 | +100% |
| yes | 2845 | 2841 | -8% | -1% | 2819 | -17% | -3% | 2763 | -22% | -8% | 19% of 2844 | +32365% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 14 | +2% | -59% | 0% of 26 | +30% |
| no | 5264 | 5228 | -15% | -40% | 5121 | -28% | -56% | 4840 | -39% | -61% | 19% of 5235 | +98% |
| yes | 2800 | 2796 | -13% | -1% | 2757 | -21% | -5% | 2675 | -24% | -10% | 14% of 2796 | +33094% |
