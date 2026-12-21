# Coin tracker

Updated 2026-12-21 21:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15064 (each once, at first sight)
- Scam filter: 10578 pass, 4486 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4191 | 4185 | -17% | -4% | 4152 | -28% | -19% | 4082 | -32% | -32% | 20% of 4185 | +22003% |
| soltracker | 9895 | 9851 | -18% | -51% | 9727 | -30% | -60% | 9404 | -33% | -64% | 16% of 9858 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15064 | 15010 | -17% | -40% | 14855 | -29% | -56% | 14469 | -32% | -61% | 18% of 15021 | +6223% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4486 | 4466 | -12% | -32% | 4415 | -37% | -60% | 4279 | -38% | -65% | 23% of 4470 | +20730% |
| pass | 10578 | 10544 | -19% | -41% | 10440 | -26% | -55% | 10190 | -30% | -60% | 16% of 10551 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11259 | 11211 | -19% | -51% | 11077 | -31% | -61% | 10736 | -34% | -65% | 17% of 11219 | +104% |
| yes | 3805 | 3799 | -10% | -1% | 3778 | -22% | -7% | 3733 | -27% | -14% | 23% of 3802 | +24170% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10847 | 10799 | -17% | -48% | 10677 | -30% | -59% | 10361 | -32% | -63% | 18% of 10810 | +104% |
| yes | 4191 | 4185 | -17% | -4% | 4152 | -28% | -19% | 4082 | -32% | -32% | 20% of 4185 | +22003% |
