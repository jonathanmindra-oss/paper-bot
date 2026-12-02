# Coin tracker

Updated 2026-12-02 11:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2703 (each once, at first sight)
- Scam filter: 1879 pass, 824 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 329 | 323 | -21% | -25% | 310 | -43% | -56% | 190 | -52% | -69% | 32% of 325 | +62% |
| jup_trend | 1440 | 1434 | -6% | -0% | 1398 | -10% | -2% | 1090 | -9% | -0% | 6% of 1434 | +65208% |
| soltracker | 1011 | 1002 | -13% | -46% | 922 | -32% | -58% | 633 | -38% | -63% | 12% of 1002 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2703 | 2683 | -10% | -3% | 2557 | -20% | -11% | 1872 | -22% | -14% | 11% of 2685 | +35694% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 824 | 818 | -2% | -0% | 781 | -16% | -2% | 616 | -18% | -3% | 14% of 818 | +116741% |
| pass | 1879 | 1865 | -13% | -6% | 1776 | -22% | -19% | 1256 | -24% | -27% | 10% of 1867 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1254 | 1242 | -17% | -48% | 1151 | -36% | -60% | 776 | -42% | -65% | 15% of 1243 | +95% |
| yes | 1449 | 1441 | -4% | -0% | 1406 | -8% | -1% | 1096 | -8% | -0% | 8% of 1442 | +64837% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1263 | 1249 | -14% | -43% | 1159 | -33% | -57% | 782 | -40% | -63% | 16% of 1251 | +95% |
| yes | 1440 | 1434 | -6% | -0% | 1398 | -10% | -2% | 1090 | -9% | -0% | 6% of 1434 | +65208% |
