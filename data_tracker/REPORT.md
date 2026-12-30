# Coin tracker

Updated 2026-12-30 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20519 (each once, at first sight)
- Scam filter: 13995 pass, 6524 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5301 | 5292 | -18% | -11% | 5261 | -31% | -40% | 5164 | -35% | -56% | 23% of 5292 | +18103% |
| soltracker | 14309 | 14271 | -20% | -51% | 14192 | -34% | -60% | 13831 | -37% | -64% | 16% of 14278 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20519 | 20468 | -18% | -44% | 20359 | -32% | -58% | 19905 | -36% | -63% | 18% of 20479 | +4750% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6524 | 6506 | -15% | -40% | 6470 | -40% | -61% | 6303 | -43% | -65% | 23% of 6510 | +14177% |
| pass | 13995 | 13962 | -20% | -44% | 13889 | -29% | -56% | 13602 | -32% | -61% | 16% of 13969 | +358% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15956 | 15915 | -21% | -51% | 15825 | -35% | -61% | 15438 | -38% | -65% | 17% of 15923 | +99% |
| yes | 4563 | 4553 | -11% | -2% | 4534 | -24% | -12% | 4467 | -27% | -21% | 24% of 4556 | +20990% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15192 | 15150 | -18% | -48% | 15072 | -33% | -59% | 14715 | -36% | -63% | 17% of 15161 | +99% |
| yes | 5301 | 5292 | -18% | -11% | 5261 | -31% | -40% | 5164 | -35% | -56% | 23% of 5292 | +18103% |
