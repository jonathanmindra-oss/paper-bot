# Coin tracker

Updated 2026-12-05 01:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5041 (each once, at first sight)
- Scam filter: 3634 pass, 1407 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 836 | 828 | -6% | -8% | 801 | -33% | -36% | 649 | -45% | -61% | 34% of 832 | +69% |
| jup_trend | 2074 | 2070 | -10% | -1% | 1983 | -15% | -3% | 1868 | -17% | -5% | 10% of 2070 | +45985% |
| soltracker | 2261 | 2231 | -13% | -50% | 2134 | -22% | -59% | 1797 | -35% | -64% | 13% of 2234 | +126% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5041 | 5000 | -11% | -8% | 4789 | -20% | -34% | 4196 | -28% | -48% | 15% of 5007 | +19098% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1407 | 1399 | -5% | -2% | 1344 | -27% | -15% | 1211 | -29% | -24% | 16% of 1400 | +67825% |
| pass | 3634 | 3601 | -13% | -14% | 3445 | -17% | -39% | 2985 | -27% | -51% | 15% of 3607 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2855 | 2820 | -14% | -48% | 2699 | -25% | -59% | 2257 | -38% | -64% | 16% of 2824 | +113% |
| yes | 2186 | 2180 | -7% | -0% | 2090 | -13% | -2% | 1939 | -16% | -5% | 14% of 2183 | +43633% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2953 | 2916 | -12% | -40% | 2792 | -23% | -56% | 2314 | -37% | -62% | 19% of 2923 | +111% |
| yes | 2074 | 2070 | -10% | -1% | 1983 | -15% | -3% | 1868 | -17% | -5% | 10% of 2070 | +45985% |
