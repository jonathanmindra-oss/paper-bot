# Coin tracker

Updated 2026-12-20 16:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14315 (each once, at first sight)
- Scam filter: 10090 pass, 4225 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4057 | 4052 | -16% | -4% | 4039 | -28% | -17% | 3954 | -32% | -29% | 20% of 4052 | +22615% |
| soltracker | 9269 | 9234 | -19% | -51% | 9140 | -30% | -60% | 8755 | -35% | -64% | 16% of 9241 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14315 | 14272 | -17% | -39% | 14165 | -29% | -56% | 13699 | -34% | -61% | 18% of 14283 | +6521% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4225 | 4210 | -12% | -31% | 4175 | -36% | -60% | 4004 | -41% | -65% | 23% of 4214 | +21914% |
| pass | 10090 | 10062 | -19% | -40% | 9990 | -26% | -55% | 9695 | -31% | -60% | 16% of 10069 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10590 | 10554 | -20% | -51% | 10455 | -31% | -61% | 10047 | -36% | -65% | 17% of 10562 | +104% |
| yes | 3725 | 3718 | -10% | -1% | 3710 | -22% | -6% | 3652 | -26% | -14% | 22% of 3721 | +24611% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10232 | 10194 | -17% | -48% | 10100 | -29% | -59% | 9719 | -35% | -63% | 18% of 10205 | +104% |
| yes | 4057 | 4052 | -16% | -4% | 4039 | -28% | -17% | 3954 | -32% | -29% | 20% of 4052 | +22615% |
