# Coin tracker

Updated 2026-12-05 00:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5022 (each once, at first sight)
- Scam filter: 3618 pass, 1404 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 832 | 821 | -6% | -9% | 797 | -33% | -36% | 637 | -46% | -63% | 34% of 825 | +70% |
| jup_trend | 2071 | 2063 | -11% | -1% | 1975 | -15% | -3% | 1858 | -17% | -5% | 10% of 2063 | +46172% |
| soltracker | 2249 | 2220 | -13% | -50% | 2106 | -21% | -59% | 1786 | -35% | -64% | 13% of 2223 | +127% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5022 | 4975 | -11% | -8% | 4750 | -19% | -34% | 4164 | -28% | -48% | 15% of 4982 | +19259% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1404 | 1396 | -5% | -2% | 1335 | -27% | -13% | 1204 | -29% | -24% | 17% of 1397 | +68333% |
| pass | 3618 | 3579 | -14% | -14% | 3415 | -17% | -39% | 2960 | -27% | -51% | 15% of 3585 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2839 | 2802 | -14% | -48% | 2666 | -25% | -59% | 2240 | -38% | -64% | 16% of 2806 | +114% |
| yes | 2183 | 2173 | -7% | -0% | 2084 | -13% | -2% | 1924 | -16% | -5% | 14% of 2176 | +43759% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2937 | 2898 | -12% | -40% | 2761 | -23% | -56% | 2292 | -37% | -63% | 19% of 2905 | +111% |
| yes | 2071 | 2063 | -11% | -1% | 1975 | -15% | -3% | 1858 | -17% | -5% | 10% of 2063 | +46172% |
