# Coin tracker

Updated 2026-12-05 07:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5173 (each once, at first sight)
- Scam filter: 3739 pass, 1434 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 851 | 844 | -6% | -7% | 830 | -32% | -32% | 682 | -43% | -57% | 34% of 848 | +67% |
| jup_trend | 2114 | 2106 | -10% | -1% | 2073 | -15% | -3% | 1911 | -18% | -6% | 11% of 2106 | +43991% |
| soltracker | 2339 | 2325 | -14% | -50% | 2259 | -24% | -59% | 1901 | -37% | -64% | 14% of 2328 | +123% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5173 | 5144 | -11% | -9% | 5032 | -21% | -34% | 4374 | -28% | -49% | 16% of 5151 | +18179% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1434 | 1428 | -5% | -2% | 1406 | -27% | -15% | 1242 | -29% | -26% | 17% of 1429 | +64838% |
| pass | 3739 | 3716 | -14% | -15% | 3626 | -18% | -40% | 3132 | -28% | -52% | 15% of 3722 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2946 | 2930 | -15% | -48% | 2850 | -26% | -59% | 2386 | -39% | -64% | 16% of 2934 | +110% |
| yes | 2227 | 2214 | -7% | -0% | 2182 | -13% | -3% | 1988 | -16% | -5% | 15% of 2217 | +41795% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3045 | 3024 | -12% | -41% | 2945 | -24% | -56% | 2449 | -37% | -62% | 19% of 3031 | +108% |
| yes | 2114 | 2106 | -10% | -1% | 2073 | -15% | -3% | 1911 | -18% | -6% | 11% of 2106 | +43991% |
