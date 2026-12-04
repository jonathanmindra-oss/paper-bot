# Coin tracker

Updated 2026-12-04 18:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 4752 (each once, at first sight)
- Scam filter: 3417 pass, 1335 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 800 | 790 | -6% | -9% | 724 | -32% | -36% | 596 | -48% | -66% | 34% of 794 | +72% |
| jup_trend | 1973 | 1961 | -10% | -1% | 1931 | -14% | -3% | 1792 | -17% | -4% | 10% of 1961 | +47223% |
| soltracker | 2107 | 2087 | -12% | -50% | 1988 | -20% | -59% | 1628 | -38% | -63% | 13% of 2088 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 4752 | 4710 | -11% | -7% | 4522 | -18% | -32% | 3902 | -29% | -46% | 15% of 4715 | +20231% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1335 | 1325 | -4% | -1% | 1279 | -25% | -10% | 1148 | -28% | -21% | 17% of 1325 | +71322% |
| pass | 3417 | 3385 | -13% | -13% | 3243 | -15% | -38% | 2754 | -30% | -50% | 14% of 3390 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 2666 | 2641 | -13% | -48% | 2497 | -24% | -59% | 2051 | -41% | -64% | 15% of 2643 | +118% |
| yes | 2086 | 2069 | -7% | -0% | 2025 | -12% | -2% | 1851 | -16% | -4% | 14% of 2072 | +45033% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 2765 | 2735 | -11% | -41% | 2577 | -21% | -56% | 2096 | -40% | -63% | 18% of 2740 | +115% |
| yes | 1973 | 1961 | -10% | -1% | 1931 | -14% | -3% | 1792 | -17% | -4% | 10% of 1961 | +47223% |
