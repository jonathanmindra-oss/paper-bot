# Coin tracker

Updated 2026-12-22 22:40 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15741 (each once, at first sight)
- Scam filter: 11013 pass, 4728 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4335 | 4328 | -17% | -5% | 4286 | -28% | -21% | 4200 | -32% | -35% | 21% of 4328 | +21318% |
| soltracker | 10440 | 10419 | -18% | -51% | 10271 | -30% | -60% | 9918 | -33% | -64% | 15% of 10426 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15741 | 15709 | -17% | -41% | 15522 | -29% | -56% | 15092 | -33% | -62% | 18% of 15720 | +5961% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4728 | 4717 | -12% | -35% | 4641 | -37% | -60% | 4494 | -39% | -65% | 23% of 4721 | +19727% |
| pass | 11013 | 10992 | -19% | -42% | 10881 | -25% | -55% | 10598 | -30% | -60% | 16% of 10999 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11832 | 11809 | -19% | -51% | 11655 | -31% | -61% | 11283 | -35% | -65% | 17% of 11817 | +105% |
| yes | 3909 | 3900 | -10% | -1% | 3867 | -22% | -7% | 3809 | -26% | -15% | 23% of 3903 | +23615% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11380 | 11355 | -17% | -48% | 11210 | -29% | -59% | 10866 | -33% | -63% | 17% of 11366 | +105% |
| yes | 4335 | 4328 | -17% | -5% | 4286 | -28% | -21% | 4200 | -32% | -35% | 21% of 4328 | +21318% |
