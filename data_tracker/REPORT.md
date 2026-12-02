# Coin tracker

Updated 2026-12-02 10:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2686 (each once, at first sight)
- Scam filter: 1868 pass, 818 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 325 | 319 | -21% | -26% | 304 | -43% | -56% | 186 | -52% | -68% | 32% of 321 | +63% |
| jup_trend | 1435 | 1429 | -6% | -0% | 1394 | -10% | -2% | 1087 | -9% | -0% | 6% of 1429 | +65395% |
| soltracker | 1002 | 982 | -14% | -46% | 918 | -32% | -58% | 627 | -37% | -62% | 12% of 982 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2686 | 2655 | -10% | -3% | 2544 | -20% | -11% | 1859 | -22% | -13% | 11% of 2657 | +35877% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 818 | 805 | -2% | -0% | 778 | -16% | -2% | 612 | -18% | -3% | 14% of 805 | +117191% |
| pass | 1868 | 1850 | -13% | -6% | 1766 | -22% | -19% | 1247 | -23% | -25% | 10% of 1852 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1243 | 1219 | -17% | -48% | 1143 | -36% | -60% | 766 | -42% | -64% | 15% of 1220 | +95% |
| yes | 1443 | 1436 | -4% | -0% | 1401 | -7% | -1% | 1093 | -7% | -0% | 8% of 1437 | +65069% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1251 | 1226 | -14% | -43% | 1150 | -33% | -57% | 772 | -40% | -63% | 16% of 1228 | +95% |
| yes | 1435 | 1429 | -6% | -0% | 1394 | -10% | -2% | 1087 | -9% | -0% | 6% of 1429 | +65395% |
