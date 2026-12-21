# Coin tracker

Updated 2026-12-21 09:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14730 (each once, at first sight)
- Scam filter: 10351 pass, 4379 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4132 | 4130 | -16% | -4% | 4109 | -27% | -18% | 4037 | -32% | -30% | 20% of 4130 | +22233% |
| soltracker | 9615 | 9588 | -18% | -51% | 9505 | -30% | -60% | 9110 | -32% | -64% | 16% of 9595 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14730 | 14697 | -17% | -39% | 14597 | -29% | -56% | 14133 | -32% | -61% | 18% of 14708 | +6332% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4379 | 4366 | -11% | -31% | 4327 | -37% | -60% | 4161 | -38% | -65% | 23% of 4370 | +21149% |
| pass | 10351 | 10331 | -19% | -41% | 10270 | -26% | -55% | 9972 | -30% | -60% | 16% of 10338 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10959 | 10931 | -19% | -51% | 10842 | -31% | -61% | 10425 | -34% | -65% | 17% of 10939 | +104% |
| yes | 3771 | 3766 | -10% | -1% | 3755 | -22% | -7% | 3708 | -27% | -14% | 23% of 3769 | +24318% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10572 | 10541 | -17% | -48% | 10462 | -29% | -59% | 10070 | -32% | -63% | 18% of 10552 | +104% |
| yes | 4132 | 4130 | -16% | -4% | 4109 | -27% | -18% | 4037 | -32% | -30% | 20% of 4130 | +22233% |
