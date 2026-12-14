# Coin tracker

Updated 2026-12-14 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10444 (each once, at first sight)
- Scam filter: 7600 pass, 2844 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3315 | 3314 | -14% | -2% | 3296 | -24% | -9% | 3234 | -28% | -17% | 17% of 3314 | +27696% |
| soltracker | 6106 | 6084 | -18% | -51% | 5956 | -32% | -60% | 5621 | -36% | -65% | 16% of 6087 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10444 | 10417 | -16% | -31% | 10271 | -29% | -54% | 9879 | -33% | -59% | 18% of 10424 | +8954% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2844 | 2833 | -9% | -12% | 2775 | -37% | -56% | 2642 | -37% | -61% | 23% of 2834 | +32919% |
| pass | 7600 | 7584 | -18% | -36% | 7496 | -26% | -53% | 7237 | -31% | -59% | 16% of 7590 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7239 | 7216 | -19% | -51% | 7087 | -33% | -61% | 6748 | -37% | -65% | 17% of 7220 | +101% |
| yes | 3205 | 3201 | -8% | -1% | 3184 | -19% | -4% | 3131 | -24% | -10% | 21% of 3204 | +28664% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7103 | 7077 | -16% | -46% | 6949 | -31% | -58% | 6619 | -35% | -63% | 19% of 7084 | +100% |
| yes | 3315 | 3314 | -14% | -2% | 3296 | -24% | -9% | 3234 | -28% | -17% | 17% of 3314 | +27696% |
