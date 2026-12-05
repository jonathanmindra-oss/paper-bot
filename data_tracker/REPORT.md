# Coin tracker

Updated 2026-12-05 15:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5380 (each once, at first sight)
- Scam filter: 3892 pass, 1488 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 892 | 877 | -6% | -7% | 853 | -32% | -29% | 763 | -41% | -52% | 34% of 881 | +66% |
| jup_trend | 2164 | 2156 | -10% | -1% | 2121 | -15% | -3% | 1948 | -18% | -6% | 11% of 2156 | +42997% |
| soltracker | 2457 | 2430 | -14% | -50% | 2360 | -24% | -59% | 2020 | -37% | -64% | 14% of 2433 | +122% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5380 | 5331 | -12% | -9% | 5203 | -21% | -35% | 4605 | -29% | -50% | 16% of 5338 | +17584% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1488 | 1476 | -5% | -2% | 1439 | -27% | -15% | 1301 | -29% | -28% | 17% of 1477 | +63354% |
| pass | 3892 | 3855 | -14% | -15% | 3764 | -18% | -41% | 3304 | -29% | -52% | 15% of 3861 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3092 | 3058 | -15% | -48% | 2971 | -26% | -59% | 2555 | -38% | -64% | 16% of 3062 | +110% |
| yes | 2288 | 2273 | -7% | -0% | 2232 | -13% | -3% | 2050 | -17% | -6% | 15% of 2276 | +40860% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3202 | 3161 | -12% | -40% | 3068 | -24% | -56% | 2643 | -37% | -62% | 19% of 3168 | +107% |
| yes | 2164 | 2156 | -10% | -1% | 2121 | -15% | -3% | 1948 | -18% | -6% | 11% of 2156 | +42997% |
