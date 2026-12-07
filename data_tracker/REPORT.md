# Coin tracker

Updated 2026-12-07 21:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6807 (each once, at first sight)
- Scam filter: 4959 pass, 1848 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1113 | -41% | -52% | 36% of 1242 | +63% |
| jup_trend | 2483 | 2479 | -10% | -1% | 2437 | -17% | -4% | 2326 | -19% | -7% | 13% of 2479 | +37431% |
| soltracker | 3250 | 3228 | -15% | -48% | 3130 | -28% | -59% | 2887 | -40% | -64% | 15% of 3231 | +114% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6807 | 6777 | -12% | -13% | 6638 | -24% | -41% | 6165 | -31% | -52% | 18% of 6784 | +13801% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1848 | 1841 | -5% | -2% | 1810 | -31% | -26% | 1720 | -33% | -42% | 20% of 1842 | +50398% |
| pass | 4959 | 4936 | -15% | -20% | 4828 | -21% | -44% | 4445 | -31% | -53% | 17% of 4942 | +76% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4168 | 4143 | -16% | -46% | 4037 | -29% | -58% | 3687 | -39% | -64% | 17% of 4147 | +103% |
| yes | 2639 | 2634 | -7% | -0% | 2601 | -15% | -3% | 2478 | -19% | -7% | 18% of 2637 | +35072% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4310 | 4284 | -13% | -38% | 4187 | -28% | -55% | 3825 | -39% | -62% | 20% of 4291 | +100% |
| yes | 2483 | 2479 | -10% | -1% | 2437 | -17% | -4% | 2326 | -19% | -7% | 13% of 2479 | +37431% |
