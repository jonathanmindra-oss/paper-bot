# Coin tracker

Updated 2026-12-29 13:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 19758 (each once, at first sight)
- Scam filter: 13515 pass, 6243 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5134 | 5128 | -18% | -10% | 5109 | -31% | -37% | 4995 | -34% | -53% | 22% of 5128 | +18638% |
| soltracker | 13707 | 13680 | -19% | -51% | 13609 | -33% | -60% | 13203 | -36% | -64% | 16% of 13687 | +103% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 19758 | 19721 | -18% | -44% | 19631 | -32% | -58% | 19121 | -35% | -63% | 18% of 19732 | +4924% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6243 | 6228 | -14% | -40% | 6198 | -40% | -61% | 6003 | -43% | -65% | 23% of 6232 | +14796% |
| pass | 13515 | 13493 | -20% | -44% | 13433 | -28% | -56% | 13118 | -32% | -62% | 16% of 13500 | +368% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15312 | 15281 | -20% | -51% | 15204 | -34% | -61% | 14771 | -38% | -65% | 17% of 15289 | +100% |
| yes | 4446 | 4440 | -11% | -2% | 4427 | -24% | -11% | 4350 | -27% | -20% | 24% of 4443 | +21495% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 14598 | 14567 | -18% | -49% | 14496 | -32% | -59% | 14100 | -36% | -63% | 17% of 14578 | +100% |
| yes | 5134 | 5128 | -18% | -10% | 5109 | -31% | -37% | 4995 | -34% | -53% | 22% of 5128 | +18638% |
