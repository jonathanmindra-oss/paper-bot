# Coin tracker

Updated 2026-12-02 22:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3112 (each once, at first sight)
- Scam filter: 2180 pass, 932 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 415 | 398 | -4% | -29% | 361 | -44% | -60% | 266 | -44% | -66% | 33% of 402 | +72% |
| jup_trend | 1555 | 1534 | -8% | -0% | 1481 | -11% | -2% | 1264 | -12% | -1% | 8% of 1534 | +61556% |
| soltracker | 1236 | 1219 | -10% | -48% | 1105 | -11% | -59% | 815 | -38% | -62% | 12% of 1219 | +128% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3112 | 3059 | -9% | -4% | 2860 | -13% | -16% | 2282 | -23% | -20% | 12% of 3063 | +31932% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 932 | 923 | +1% | -1% | 875 | -19% | -3% | 716 | -17% | -5% | 15% of 923 | +104208% |
| pass | 2180 | 2136 | -13% | -8% | 1985 | -11% | -24% | 1566 | -27% | -34% | 11% of 2140 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1541 | 1515 | -12% | -50% | 1371 | -18% | -60% | 1013 | -40% | -64% | 15% of 1516 | +118% |
| yes | 1571 | 1544 | -6% | -0% | 1489 | -9% | -2% | 1269 | -10% | -1% | 10% of 1547 | +61226% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1557 | 1525 | -10% | -45% | 1379 | -16% | -58% | 1018 | -38% | -62% | 16% of 1529 | +118% |
| yes | 1555 | 1534 | -8% | -0% | 1481 | -11% | -2% | 1264 | -12% | -1% | 8% of 1534 | +61556% |
