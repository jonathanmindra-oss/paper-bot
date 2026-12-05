# Coin tracker

Updated 2026-12-05 02:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5069 (each once, at first sight)
- Scam filter: 3658 pass, 1411 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 840 | 830 | -6% | -8% | 807 | -33% | -35% | 652 | -45% | -61% | 34% of 834 | +69% |
| jup_trend | 2079 | 2073 | -10% | -1% | 1990 | -15% | -3% | 1876 | -17% | -5% | 10% of 2073 | +45824% |
| soltracker | 2280 | 2258 | -13% | -50% | 2143 | -22% | -59% | 1816 | -36% | -64% | 13% of 2261 | +125% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5069 | 5031 | -11% | -8% | 4811 | -20% | -34% | 4226 | -28% | -48% | 15% of 5038 | +19011% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1411 | 1406 | -5% | -2% | 1349 | -27% | -15% | 1215 | -29% | -26% | 16% of 1407 | +67574% |
| pass | 3658 | 3625 | -13% | -14% | 3462 | -17% | -40% | 3011 | -27% | -51% | 15% of 3631 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2875 | 2849 | -14% | -48% | 2714 | -25% | -59% | 2279 | -38% | -64% | 16% of 2853 | +113% |
| yes | 2194 | 2182 | -7% | -0% | 2097 | -13% | -2% | 1947 | -16% | -5% | 14% of 2185 | +43487% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2976 | 2944 | -12% | -40% | 2807 | -23% | -56% | 2336 | -37% | -62% | 19% of 2951 | +110% |
| yes | 2079 | 2073 | -10% | -1% | 1990 | -15% | -3% | 1876 | -17% | -5% | 10% of 2073 | +45824% |
