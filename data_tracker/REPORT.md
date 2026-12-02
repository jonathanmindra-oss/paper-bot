# Coin tracker

Updated 2026-12-02 09:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2641 (each once, at first sight)
- Scam filter: 1839 pass, 802 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 320 | 315 | -21% | -27% | 292 | -43% | -56% | 169 | -50% | -67% | 31% of 317 | +61% |
| jup_trend | 1424 | 1417 | -6% | -0% | 1363 | -9% | -2% | 1075 | -8% | -0% | 6% of 1417 | +66882% |
| soltracker | 972 | 956 | -13% | -46% | 900 | -33% | -58% | 601 | -36% | -62% | 12% of 956 | +85% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2641 | 2614 | -10% | -3% | 2483 | -20% | -11% | 1808 | -21% | -12% | 11% of 2616 | +36750% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 802 | 796 | -2% | -0% | 758 | -17% | -2% | 596 | -17% | -2% | 13% of 796 | +120277% |
| pass | 1839 | 1818 | -13% | -6% | 1725 | -22% | -19% | 1212 | -22% | -24% | 10% of 1820 | +47% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1207 | 1188 | -17% | -48% | 1120 | -36% | -60% | 732 | -41% | -64% | 15% of 1189 | +81% |
| yes | 1434 | 1426 | -4% | -0% | 1363 | -7% | -1% | 1076 | -7% | -0% | 7% of 1427 | +66881% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1217 | 1197 | -14% | -43% | 1120 | -34% | -57% | 733 | -38% | -63% | 16% of 1199 | +81% |
| yes | 1424 | 1417 | -6% | -0% | 1363 | -9% | -2% | 1075 | -8% | -0% | 6% of 1417 | +66882% |
