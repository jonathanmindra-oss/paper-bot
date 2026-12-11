# Coin tracker

Updated 2026-12-11 00:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8638 (each once, at first sight)
- Scam filter: 6360 pass, 2278 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2930 | 2918 | -13% | -1% | 2872 | -21% | -6% | 2775 | -24% | -11% | 15% of 2918 | +31774% |
| soltracker | 4663 | 4637 | -16% | -49% | 4519 | -29% | -60% | 4144 | -32% | -64% | 15% of 4640 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8638 | 8596 | -14% | -23% | 8436 | -26% | -50% | 7972 | -29% | -56% | 18% of 8603 | +10879% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2278 | 2271 | -7% | -5% | 2234 | -33% | -42% | 2127 | -34% | -55% | 22% of 2272 | +40857% |
| pass | 6360 | 6325 | -17% | -30% | 6202 | -23% | -50% | 5845 | -27% | -56% | 16% of 6331 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5709 | 5678 | -18% | -48% | 5547 | -30% | -60% | 5144 | -33% | -64% | 17% of 5682 | +100% |
| yes | 2929 | 2918 | -8% | -1% | 2889 | -18% | -4% | 2828 | -22% | -8% | 20% of 2921 | +31583% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5682 | 5652 | -15% | -42% | 5538 | -29% | -57% | 5171 | -32% | -61% | 19% of 5659 | +98% |
| yes | 2930 | 2918 | -13% | -1% | 2872 | -21% | -6% | 2775 | -24% | -11% | 15% of 2918 | +31774% |
