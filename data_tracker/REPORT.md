# Coin tracker

Updated 2026-12-07 14:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6644 (each once, at first sight)
- Scam filter: 4833 pass, 1811 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1197 | -32% | -29% | 1065 | -40% | -50% | 35% of 1242 | +65% |
| jup_trend | 2437 | 2426 | -11% | -1% | 2405 | -16% | -4% | 2282 | -18% | -7% | 12% of 2426 | +37928% |
| soltracker | 3132 | 3105 | -15% | -49% | 3095 | -28% | -60% | 2794 | -40% | -64% | 15% of 3108 | +115% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6644 | 6603 | -12% | -12% | 6532 | -24% | -41% | 5990 | -31% | -52% | 18% of 6610 | +14024% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1811 | 1803 | -5% | -2% | 1787 | -31% | -26% | 1664 | -32% | -40% | 20% of 1804 | +51045% |
| pass | 4833 | 4800 | -15% | -19% | 4745 | -21% | -44% | 4326 | -30% | -53% | 17% of 4806 | +77% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 4040 | 4009 | -16% | -46% | 3965 | -29% | -59% | 3557 | -39% | -64% | 17% of 4013 | +105% |
| yes | 2604 | 2594 | -7% | -0% | 2567 | -15% | -3% | 2433 | -19% | -6% | 18% of 2597 | +35535% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 4193 | 4163 | -13% | -38% | 4113 | -28% | -56% | 3694 | -38% | -61% | 21% of 4170 | +101% |
| yes | 2437 | 2426 | -11% | -1% | 2405 | -16% | -4% | 2282 | -18% | -7% | 12% of 2426 | +37928% |
