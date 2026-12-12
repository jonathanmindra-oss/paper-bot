# Coin tracker

Updated 2026-12-12 02:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9267 (each once, at first sight)
- Scam filter: 6831 pass, 2436 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3095 | 3087 | -14% | -2% | 3050 | -22% | -7% | 2956 | -26% | -13% | 16% of 3087 | +29924% |
| soltracker | 5137 | 5127 | -17% | -49% | 5018 | -30% | -60% | 4714 | -34% | -64% | 15% of 5130 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9267 | 9245 | -15% | -26% | 9101 | -26% | -51% | 8707 | -31% | -57% | 18% of 9252 | +10092% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2436 | 2434 | -7% | -6% | 2398 | -34% | -50% | 2291 | -35% | -58% | 23% of 2435 | +38072% |
| pass | 6831 | 6811 | -18% | -32% | 6703 | -24% | -51% | 6416 | -30% | -57% | 16% of 6817 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6226 | 6212 | -18% | -49% | 6097 | -31% | -60% | 5766 | -35% | -65% | 17% of 6216 | +101% |
| yes | 3041 | 3033 | -8% | -1% | 3004 | -18% | -4% | 2941 | -23% | -9% | 20% of 3036 | +30377% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6146 | 6132 | -15% | -43% | 6025 | -29% | -57% | 5725 | -33% | -62% | 19% of 6139 | +100% |
| yes | 3095 | 3087 | -14% | -2% | 3050 | -22% | -7% | 2956 | -26% | -13% | 16% of 3087 | +29924% |
