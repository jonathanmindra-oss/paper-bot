# Coin tracker

Updated 2026-12-11 04:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8755 (each once, at first sight)
- Scam filter: 6455 pass, 2300 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2965 | 2961 | -14% | -2% | 2905 | -21% | -6% | 2800 | -24% | -11% | 15% of 2961 | +31413% |
| soltracker | 4749 | 4727 | -17% | -49% | 4617 | -29% | -60% | 4234 | -32% | -64% | 15% of 4730 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8755 | 8725 | -15% | -24% | 8565 | -26% | -50% | 8084 | -30% | -56% | 18% of 8732 | +10717% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2300 | 2294 | -7% | -5% | 2263 | -33% | -43% | 2158 | -34% | -55% | 22% of 2295 | +40335% |
| pass | 6455 | 6431 | -18% | -31% | 6302 | -23% | -51% | 5926 | -28% | -56% | 16% of 6437 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5806 | 5781 | -18% | -48% | 5654 | -30% | -60% | 5242 | -33% | -64% | 17% of 5785 | +100% |
| yes | 2949 | 2944 | -8% | -1% | 2911 | -18% | -4% | 2842 | -22% | -9% | 20% of 2947 | +31345% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5764 | 5738 | -15% | -42% | 5634 | -28% | -57% | 5258 | -32% | -61% | 19% of 5745 | +98% |
| yes | 2965 | 2961 | -14% | -2% | 2905 | -21% | -6% | 2800 | -24% | -11% | 15% of 2961 | +31413% |
