# Coin tracker

Updated 2026-12-05 08:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5189 (each once, at first sight)
- Scam filter: 3751 pass, 1438 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 854 | 847 | -6% | -7% | 833 | -32% | -31% | 694 | -42% | -55% | 35% of 851 | +67% |
| jup_trend | 2116 | 2113 | -10% | -1% | 2078 | -15% | -3% | 1915 | -18% | -6% | 11% of 2113 | +43885% |
| soltracker | 2350 | 2336 | -13% | -50% | 2268 | -24% | -59% | 1910 | -37% | -64% | 14% of 2339 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5189 | 5165 | -11% | -9% | 5049 | -21% | -34% | 4399 | -28% | -49% | 16% of 5172 | +18118% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1438 | 1433 | -5% | -2% | 1407 | -27% | -15% | 1250 | -30% | -26% | 17% of 1434 | +64792% |
| pass | 3751 | 3732 | -14% | -15% | 3642 | -18% | -41% | 3149 | -28% | -51% | 15% of 3738 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2959 | 2942 | -15% | -48% | 2862 | -27% | -59% | 2403 | -39% | -64% | 16% of 2946 | +110% |
| yes | 2230 | 2223 | -7% | -0% | 2187 | -13% | -3% | 1996 | -16% | -5% | 15% of 2226 | +41700% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3059 | 3038 | -12% | -40% | 2957 | -24% | -56% | 2470 | -37% | -62% | 19% of 3045 | +108% |
| yes | 2116 | 2113 | -10% | -1% | 2078 | -15% | -3% | 1915 | -18% | -6% | 11% of 2113 | +43885% |
