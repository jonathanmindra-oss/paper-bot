# Coin tracker

Updated 2026-12-03 09:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3565 (each once, at first sight)
- Scam filter: 2505 pass, 1060 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 516 | 499 | -4% | -28% | 460 | -45% | -60% | 318 | -46% | -68% | 32% of 503 | +87% |
| jup_trend | 1711 | 1706 | -8% | -0% | 1610 | -12% | -2% | 1424 | -12% | -2% | 8% of 1706 | +56629% |
| soltracker | 1448 | 1430 | -10% | -50% | 1343 | -14% | -60% | 972 | -30% | -62% | 12% of 1430 | +135% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3565 | 3525 | -9% | -6% | 3308 | -16% | -24% | 2639 | -21% | -26% | 13% of 3529 | +27625% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1060 | 1049 | -0% | -1% | 981 | -22% | -6% | 802 | -19% | -7% | 15% of 1049 | +92965% |
| pass | 2505 | 2476 | -12% | -10% | 2327 | -13% | -34% | 1837 | -22% | -37% | 12% of 2480 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1821 | 1793 | -11% | -50% | 1684 | -21% | -61% | 1206 | -35% | -64% | 15% of 1794 | +125% |
| yes | 1744 | 1732 | -6% | -0% | 1624 | -10% | -2% | 1433 | -10% | -2% | 10% of 1735 | +56141% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1854 | 1819 | -9% | -46% | 1698 | -19% | -58% | 1215 | -32% | -62% | 17% of 1823 | +123% |
| yes | 1711 | 1706 | -8% | -0% | 1610 | -12% | -2% | 1424 | -12% | -2% | 8% of 1706 | +56629% |
