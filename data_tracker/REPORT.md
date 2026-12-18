# Coin tracker

Updated 2026-12-18 08:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13035 (each once, at first sight)
- Scam filter: 9273 pass, 3762 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3830 | 3826 | -16% | -3% | 3806 | -27% | -14% | 3701 | -31% | -24% | 19% of 3826 | +23995% |
| soltracker | 8204 | 8171 | -19% | -51% | 8078 | -30% | -61% | 7682 | -36% | -65% | 16% of 8178 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13035 | 12994 | -17% | -38% | 12883 | -29% | -56% | 12387 | -34% | -61% | 18% of 13005 | +7159% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3762 | 3748 | -12% | -28% | 3708 | -39% | -60% | 3561 | -41% | -65% | 23% of 3752 | +24656% |
| pass | 9273 | 9246 | -19% | -40% | 9175 | -25% | -55% | 8826 | -31% | -60% | 16% of 9253 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9460 | 9425 | -20% | -51% | 9327 | -32% | -61% | 8909 | -37% | -65% | 17% of 9433 | +103% |
| yes | 3575 | 3569 | -10% | -1% | 3556 | -22% | -6% | 3478 | -26% | -12% | 22% of 3572 | +25673% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9179 | 9142 | -18% | -48% | 9051 | -30% | -59% | 8660 | -35% | -63% | 18% of 9153 | +103% |
| yes | 3830 | 3826 | -16% | -3% | 3806 | -27% | -14% | 3701 | -31% | -24% | 19% of 3826 | +23995% |
