# Coin tracker

Updated 2026-12-11 04:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8757 (each once, at first sight)
- Scam filter: 6457 pass, 2300 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2967 | 2962 | -14% | -2% | 2911 | -21% | -6% | 2801 | -24% | -11% | 15% of 2962 | +31349% |
| soltracker | 4749 | 4727 | -17% | -49% | 4630 | -29% | -60% | 4245 | -32% | -64% | 15% of 4730 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8757 | 8726 | -15% | -24% | 8583 | -26% | -50% | 8096 | -30% | -56% | 18% of 8733 | +10695% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2300 | 2294 | -7% | -5% | 2268 | -33% | -44% | 2160 | -34% | -55% | 22% of 2295 | +40246% |
| pass | 6457 | 6432 | -18% | -31% | 6315 | -23% | -51% | 5936 | -28% | -56% | 16% of 6438 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5808 | 5781 | -18% | -48% | 5669 | -30% | -60% | 5254 | -33% | -64% | 17% of 5785 | +100% |
| yes | 2949 | 2945 | -8% | -1% | 2914 | -18% | -4% | 2842 | -22% | -9% | 20% of 2948 | +31313% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5764 | 5738 | -15% | -42% | 5646 | -28% | -57% | 5269 | -32% | -61% | 19% of 5745 | +99% |
| yes | 2967 | 2962 | -14% | -2% | 2911 | -21% | -6% | 2801 | -24% | -11% | 15% of 2962 | +31349% |
