# Coin tracker

Updated 2026-12-23 04:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 15917 (each once, at first sight)
- Scam filter: 11123 pass, 4794 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4379 | 4377 | -17% | -5% | 4332 | -28% | -23% | 4234 | -32% | -36% | 21% of 4377 | +21093% |
| soltracker | 10574 | 10546 | -18% | -51% | 10435 | -30% | -60% | 10033 | -33% | -64% | 16% of 10553 | +110% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 15917 | 15883 | -17% | -41% | 15729 | -29% | -57% | 15236 | -33% | -62% | 18% of 15894 | +5884% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4794 | 4784 | -13% | -36% | 4724 | -38% | -60% | 4543 | -39% | -65% | 23% of 4788 | +19382% |
| pass | 11123 | 11099 | -19% | -42% | 11005 | -25% | -55% | 10693 | -30% | -61% | 16% of 11106 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 11976 | 11946 | -19% | -51% | 11826 | -31% | -61% | 11404 | -35% | -65% | 17% of 11954 | +105% |
| yes | 3941 | 3937 | -10% | -1% | 3903 | -22% | -7% | 3832 | -26% | -15% | 23% of 3940 | +23399% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11512 | 11480 | -17% | -48% | 11371 | -29% | -59% | 10976 | -33% | -63% | 17% of 11491 | +105% |
| yes | 4379 | 4377 | -17% | -5% | 4332 | -28% | -23% | 4234 | -32% | -36% | 21% of 4377 | +21093% |
