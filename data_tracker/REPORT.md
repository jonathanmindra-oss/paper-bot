# Coin tracker

Updated 2026-12-21 23:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15118 (each once, at first sight)
- Scam filter: 10615 pass, 4503 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4204 | 4194 | -17% | -4% | 4159 | -28% | -19% | 4093 | -33% | -32% | 20% of 4194 | +21966% |
| soltracker | 9937 | 9902 | -18% | -51% | 9766 | -30% | -60% | 9426 | -33% | -64% | 16% of 9909 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15118 | 15070 | -17% | -40% | 14901 | -29% | -56% | 14502 | -32% | -61% | 18% of 15081 | +6205% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4503 | 4487 | -12% | -32% | 4435 | -37% | -60% | 4293 | -38% | -65% | 23% of 4491 | +20637% |
| pass | 10615 | 10583 | -19% | -41% | 10466 | -26% | -55% | 10209 | -30% | -60% | 16% of 10590 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11304 | 11266 | -19% | -51% | 11117 | -31% | -61% | 10760 | -34% | -65% | 17% of 11274 | +104% |
| yes | 3814 | 3804 | -10% | -1% | 3784 | -22% | -7% | 3742 | -27% | -14% | 23% of 3807 | +24131% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10888 | 10850 | -17% | -48% | 10716 | -30% | -59% | 10383 | -32% | -63% | 18% of 10861 | +104% |
| yes | 4204 | 4194 | -17% | -4% | 4159 | -28% | -19% | 4093 | -33% | -32% | 20% of 4194 | +21966% |
