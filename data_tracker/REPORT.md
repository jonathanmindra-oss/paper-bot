# Coin tracker

Updated 2026-12-31 02:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20734 (each once, at first sight)
- Scam filter: 14153 pass, 6581 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5357 | 5352 | -18% | -12% | 5318 | -31% | -41% | 5223 | -35% | -58% | 23% of 5352 | +17910% |
| soltracker | 14472 | 14440 | -20% | -51% | 14350 | -34% | -60% | 14029 | -37% | -64% | 16% of 14447 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20734 | 20693 | -19% | -44% | 20572 | -32% | -58% | 20161 | -36% | -63% | 18% of 20704 | +4702% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6581 | 6568 | -15% | -41% | 6538 | -40% | -60% | 6396 | -43% | -65% | 23% of 6572 | +14031% |
| pass | 14153 | 14125 | -20% | -44% | 14034 | -29% | -56% | 13765 | -33% | -62% | 16% of 14132 | +355% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16128 | 16096 | -21% | -51% | 15998 | -35% | -60% | 15650 | -38% | -65% | 17% of 16104 | +98% |
| yes | 4606 | 4597 | -11% | -2% | 4574 | -24% | -12% | 4511 | -28% | -21% | 25% of 4600 | +20807% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15351 | 15315 | -19% | -48% | 15228 | -33% | -58% | 14912 | -36% | -63% | 17% of 15326 | +98% |
| yes | 5357 | 5352 | -18% | -12% | 5318 | -31% | -41% | 5223 | -35% | -58% | 23% of 5352 | +17910% |
