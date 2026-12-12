# Coin tracker

Updated 2026-12-12 01:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9252 (each once, at first sight)
- Scam filter: 6817 pass, 2435 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3087 | 3080 | -14% | -2% | 3042 | -22% | -7% | 2945 | -26% | -13% | 16% of 3080 | +30002% |
| soltracker | 5130 | 5103 | -17% | -49% | 5004 | -29% | -60% | 4690 | -34% | -64% | 15% of 5106 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9252 | 9214 | -15% | -26% | 9080 | -27% | -51% | 8674 | -31% | -57% | 18% of 9221 | +10115% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2435 | 2425 | -7% | -6% | 2394 | -34% | -49% | 2282 | -35% | -58% | 23% of 2426 | +38136% |
| pass | 6817 | 6789 | -17% | -32% | 6686 | -24% | -51% | 6392 | -29% | -57% | 16% of 6795 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6216 | 6185 | -18% | -49% | 6082 | -31% | -60% | 5740 | -35% | -65% | 17% of 6189 | +101% |
| yes | 3036 | 3029 | -8% | -1% | 2998 | -18% | -4% | 2934 | -23% | -9% | 20% of 3032 | +30438% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6139 | 6108 | -15% | -43% | 6012 | -29% | -57% | 5703 | -33% | -62% | 19% of 6115 | +100% |
| yes | 3087 | 3080 | -14% | -2% | 3042 | -22% | -7% | 2945 | -26% | -13% | 16% of 3080 | +30002% |
