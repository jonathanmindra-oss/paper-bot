# Coin tracker

Updated 2027-01-02 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 21856 (each once, at first sight)
- Scam filter: 14948 pass, 6908 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5630 | 5627 | -19% | -13% | 5586 | -32% | -45% | 5491 | -36% | -62% | 24% of 5627 | +17055% |
| soltracker | 15335 | 15309 | -19% | -50% | 15193 | -33% | -59% | 14861 | -37% | -64% | 15% of 15316 | +100% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 21856 | 21823 | -18% | -43% | 21671 | -32% | -57% | 21247 | -36% | -63% | 18% of 21834 | +4468% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6908 | 6897 | -15% | -40% | 6849 | -40% | -60% | 6748 | -43% | -65% | 23% of 6901 | +13397% |
| pass | 14948 | 14926 | -20% | -44% | 14822 | -28% | -56% | 14499 | -33% | -62% | 17% of 14933 | +341% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 17054 | 17026 | -20% | -51% | 16905 | -34% | -60% | 16546 | -39% | -64% | 16% of 17034 | +98% |
| yes | 4802 | 4797 | -11% | -2% | 4766 | -25% | -13% | 4701 | -28% | -25% | 26% of 4800 | +19972% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 16200 | 16170 | -18% | -48% | 16059 | -32% | -58% | 15730 | -36% | -63% | 17% of 16181 | +98% |
| yes | 5630 | 5627 | -19% | -13% | 5586 | -32% | -45% | 5491 | -36% | -62% | 24% of 5627 | +17055% |
