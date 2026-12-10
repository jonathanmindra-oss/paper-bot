# Coin tracker

Updated 2026-12-10 23:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8618 (each once, at first sight)
- Scam filter: 6342 pass, 2276 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2920 | 2911 | -13% | -1% | 2860 | -20% | -6% | 2769 | -25% | -11% | 15% of 2911 | +31907% |
| soltracker | 4653 | 4629 | -16% | -49% | 4482 | -29% | -60% | 4134 | -32% | -64% | 15% of 4632 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8618 | 8582 | -14% | -23% | 8388 | -26% | -49% | 7956 | -29% | -56% | 18% of 8589 | +10941% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2276 | 2268 | -7% | -5% | 2225 | -33% | -41% | 2124 | -34% | -55% | 22% of 2269 | +41022% |
| pass | 6342 | 6314 | -17% | -30% | 6163 | -23% | -50% | 5832 | -28% | -56% | 16% of 6320 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5696 | 5668 | -18% | -48% | 5508 | -30% | -60% | 5129 | -33% | -64% | 17% of 5672 | +100% |
| yes | 2922 | 2914 | -8% | -1% | 2880 | -18% | -3% | 2827 | -22% | -8% | 20% of 2917 | +31681% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5672 | 5645 | -15% | -42% | 5502 | -29% | -57% | 5161 | -32% | -61% | 19% of 5652 | +98% |
| yes | 2920 | 2911 | -13% | -1% | 2860 | -20% | -6% | 2769 | -25% | -11% | 15% of 2911 | +31907% |
