# Coin tracker

Updated 2026-12-11 01:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8696 (each once, at first sight)
- Scam filter: 6408 pass, 2288 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2951 | 2938 | -14% | -2% | 2889 | -21% | -6% | 2787 | -24% | -11% | 15% of 2938 | +31587% |
| soltracker | 4703 | 4679 | -17% | -49% | 4559 | -29% | -60% | 4193 | -32% | -64% | 15% of 4682 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8696 | 8657 | -15% | -23% | 8493 | -26% | -50% | 8032 | -29% | -56% | 18% of 8664 | +10807% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2288 | 2280 | -7% | -5% | 2250 | -33% | -43% | 2142 | -34% | -55% | 22% of 2281 | +40567% |
| pass | 6408 | 6377 | -18% | -31% | 6243 | -23% | -50% | 5890 | -28% | -56% | 16% of 6383 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5755 | 5726 | -18% | -48% | 5593 | -30% | -60% | 5196 | -33% | -64% | 17% of 5730 | +100% |
| yes | 2941 | 2931 | -8% | -1% | 2900 | -18% | -4% | 2836 | -22% | -8% | 20% of 2934 | +31463% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5719 | 5693 | -15% | -42% | 5578 | -29% | -57% | 5219 | -32% | -61% | 19% of 5700 | +98% |
| yes | 2951 | 2938 | -14% | -2% | 2889 | -21% | -6% | 2787 | -24% | -11% | 15% of 2938 | +31587% |
