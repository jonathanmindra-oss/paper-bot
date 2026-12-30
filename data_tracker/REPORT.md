# Coin tracker

Updated 2026-12-30 15:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20426 (each once, at first sight)
- Scam filter: 13935 pass, 6491 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5277 | 5270 | -18% | -11% | 5253 | -31% | -40% | 5143 | -35% | -56% | 23% of 5270 | +18130% |
| soltracker | 14240 | 14213 | -20% | -51% | 14133 | -33% | -60% | 13750 | -37% | -64% | 16% of 14220 | +102% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20426 | 20389 | -19% | -44% | 20293 | -32% | -58% | 19806 | -36% | -63% | 18% of 20400 | +4766% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6491 | 6479 | -15% | -41% | 6443 | -40% | -61% | 6267 | -43% | -65% | 23% of 6483 | +14236% |
| pass | 13935 | 13910 | -20% | -44% | 13850 | -29% | -56% | 13539 | -32% | -61% | 16% of 13917 | +359% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15879 | 15849 | -21% | -51% | 15761 | -35% | -61% | 15356 | -38% | -65% | 17% of 15857 | +99% |
| yes | 4547 | 4540 | -11% | -2% | 4532 | -24% | -12% | 4450 | -28% | -21% | 24% of 4543 | +20999% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15123 | 15093 | -19% | -49% | 15014 | -33% | -59% | 14637 | -36% | -63% | 17% of 15104 | +99% |
| yes | 5277 | 5270 | -18% | -11% | 5253 | -31% | -40% | 5143 | -35% | -56% | 23% of 5270 | +18130% |
