# Coin tracker

Updated 2026-12-18 12:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 13110 (each once, at first sight)
- Scam filter: 9327 pass, 3783 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3843 | 3840 | -16% | -3% | 3823 | -27% | -15% | 3710 | -31% | -24% | 19% of 3840 | +23888% |
| soltracker | 8267 | 8245 | -19% | -51% | 8148 | -30% | -61% | 7745 | -36% | -65% | 16% of 8252 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 13110 | 13081 | -17% | -38% | 12970 | -29% | -56% | 12457 | -34% | -61% | 18% of 13092 | +7112% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3783 | 3773 | -12% | -29% | 3739 | -39% | -60% | 3584 | -41% | -65% | 23% of 3777 | +24453% |
| pass | 9327 | 9308 | -19% | -40% | 9231 | -25% | -55% | 8873 | -31% | -60% | 16% of 9315 | +85% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 9529 | 9504 | -20% | -51% | 9402 | -32% | -61% | 8973 | -37% | -65% | 17% of 9512 | +102% |
| yes | 3581 | 3577 | -9% | -1% | 3568 | -22% | -6% | 3484 | -26% | -12% | 22% of 3580 | +25587% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 9241 | 9215 | -18% | -48% | 9121 | -30% | -59% | 8721 | -36% | -63% | 18% of 9226 | +102% |
| yes | 3843 | 3840 | -16% | -3% | 3823 | -27% | -15% | 3710 | -31% | -24% | 19% of 3840 | +23888% |
