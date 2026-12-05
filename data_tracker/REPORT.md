# Coin tracker

Updated 2026-12-05 14:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5336 (each once, at first sight)
- Scam filter: 3860 pass, 1476 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 880 | 873 | -6% | -7% | 850 | -32% | -29% | 742 | -42% | -52% | 34% of 877 | +66% |
| jup_trend | 2155 | 2148 | -10% | -1% | 2116 | -16% | -3% | 1934 | -18% | -6% | 11% of 2148 | +43098% |
| soltracker | 2433 | 2411 | -14% | -50% | 2342 | -24% | -59% | 2003 | -37% | -64% | 14% of 2414 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5336 | 5300 | -11% | -9% | 5177 | -21% | -35% | 4557 | -29% | -49% | 16% of 5307 | +17672% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1476 | 1463 | -5% | -2% | 1436 | -27% | -15% | 1286 | -30% | -27% | 17% of 1464 | +63486% |
| pass | 3860 | 3837 | -14% | -15% | 3741 | -18% | -41% | 3271 | -29% | -52% | 15% of 3843 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3061 | 3034 | -15% | -48% | 2950 | -26% | -59% | 2524 | -39% | -64% | 16% of 3038 | +110% |
| yes | 2275 | 2266 | -7% | -0% | 2227 | -13% | -3% | 2033 | -17% | -5% | 15% of 2269 | +40952% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3167 | 3138 | -12% | -40% | 3047 | -24% | -56% | 2609 | -37% | -62% | 19% of 3145 | +107% |
| yes | 2155 | 2148 | -10% | -1% | 2116 | -16% | -3% | 1934 | -18% | -6% | 11% of 2148 | +43098% |
