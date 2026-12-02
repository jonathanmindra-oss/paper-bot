# Coin tracker

Updated 2026-12-02 11:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2717 (each once, at first sight)
- Scam filter: 1888 pass, 829 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 332 | 323 | -21% | -25% | 310 | -43% | -56% | 191 | -52% | -68% | 32% of 325 | +62% |
| jup_trend | 1443 | 1435 | -6% | -0% | 1401 | -10% | -2% | 1092 | -9% | -0% | 6% of 1435 | +65068% |
| soltracker | 1021 | 1002 | -13% | -46% | 928 | -32% | -58% | 633 | -38% | -63% | 12% of 1002 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2717 | 2684 | -10% | -3% | 2565 | -20% | -11% | 1875 | -22% | -14% | 11% of 2686 | +35583% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 829 | 818 | -2% | -0% | 781 | -16% | -2% | 617 | -18% | -3% | 14% of 818 | +116741% |
| pass | 1888 | 1866 | -13% | -6% | 1784 | -22% | -19% | 1258 | -24% | -27% | 10% of 1868 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1264 | 1242 | -17% | -48% | 1157 | -36% | -60% | 778 | -42% | -65% | 15% of 1243 | +95% |
| yes | 1453 | 1442 | -4% | -0% | 1408 | -8% | -1% | 1097 | -8% | -0% | 8% of 1443 | +64745% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1274 | 1249 | -14% | -43% | 1164 | -33% | -57% | 783 | -40% | -63% | 16% of 1251 | +95% |
| yes | 1443 | 1435 | -6% | -0% | 1401 | -10% | -2% | 1092 | -9% | -0% | 6% of 1435 | +65068% |
