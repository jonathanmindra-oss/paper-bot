# Coin tracker

Updated 2026-12-02 12:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2723 (each once, at first sight)
- Scam filter: 1891 pass, 832 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 336 | 324 | -21% | -26% | 310 | -43% | -56% | 194 | -52% | -69% | 32% of 326 | +62% |
| jup_trend | 1445 | 1437 | -6% | -0% | 1403 | -10% | -2% | 1096 | -9% | -0% | 6% of 1437 | +64976% |
| soltracker | 1021 | 1002 | -13% | -46% | 928 | -32% | -58% | 644 | -38% | -62% | 12% of 1002 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2723 | 2687 | -10% | -3% | 2567 | -20% | -11% | 1893 | -22% | -15% | 11% of 2689 | +35556% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 832 | 818 | -2% | -0% | 783 | -16% | -2% | 627 | -18% | -3% | 14% of 818 | +116443% |
| pass | 1891 | 1869 | -13% | -6% | 1784 | -22% | -19% | 1266 | -24% | -27% | 10% of 1871 | +54% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1267 | 1242 | -17% | -48% | 1157 | -36% | -60% | 792 | -42% | -65% | 15% of 1243 | +95% |
| yes | 1456 | 1445 | -4% | -0% | 1410 | -8% | -1% | 1101 | -7% | -0% | 8% of 1446 | +64653% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1278 | 1250 | -14% | -43% | 1164 | -33% | -57% | 797 | -40% | -63% | 16% of 1252 | +95% |
| yes | 1445 | 1437 | -6% | -0% | 1403 | -10% | -2% | 1096 | -9% | -0% | 6% of 1437 | +64976% |
