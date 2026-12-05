# Coin tracker

Updated 2026-12-05 05:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5136 (each once, at first sight)
- Scam filter: 3710 pass, 1426 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 846 | 841 | -6% | -7% | 821 | -33% | -33% | 673 | -43% | -58% | 34% of 845 | +68% |
| jup_trend | 2098 | 2091 | -10% | -1% | 2063 | -15% | -3% | 1904 | -18% | -5% | 11% of 2091 | +44203% |
| soltracker | 2323 | 2309 | -13% | -50% | 2221 | -23% | -59% | 1874 | -36% | -64% | 14% of 2312 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5136 | 5110 | -11% | -9% | 4976 | -20% | -34% | 4331 | -28% | -49% | 16% of 5117 | +18382% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1426 | 1423 | -5% | -2% | 1396 | -27% | -13% | 1234 | -29% | -25% | 17% of 1424 | +65301% |
| pass | 3710 | 3687 | -14% | -15% | 3580 | -18% | -40% | 3097 | -28% | -51% | 15% of 3693 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2930 | 2911 | -15% | -48% | 2803 | -26% | -59% | 2350 | -38% | -64% | 16% of 2915 | +111% |
| yes | 2206 | 2199 | -7% | -0% | 2173 | -13% | -3% | 1981 | -16% | -5% | 15% of 2202 | +41967% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3024 | 3005 | -12% | -40% | 2899 | -24% | -56% | 2413 | -37% | -62% | 19% of 3012 | +109% |
| yes | 2098 | 2091 | -10% | -1% | 2063 | -15% | -3% | 1904 | -18% | -5% | 11% of 2091 | +44203% |
