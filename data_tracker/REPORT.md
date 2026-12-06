# Coin tracker

Updated 2026-12-06 07:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 5843 (each once, at first sight)
- Scam filter: 4230 pass, 1613 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1023 | 1014 | -8% | -8% | 968 | -32% | -31% | 848 | -39% | -48% | 35% of 1018 | +65% |
| jup_trend | 2257 | 2255 | -10% | -1% | 2233 | -16% | -3% | 2114 | -20% | -7% | 11% of 2255 | +40843% |
| soltracker | 2710 | 2695 | -15% | -49% | 2621 | -25% | -59% | 2342 | -38% | -64% | 14% of 2698 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 5843 | 5817 | -12% | -10% | 5680 | -22% | -37% | 5173 | -30% | -51% | 16% of 5824 | +16114% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1613 | 1610 | -5% | -2% | 1566 | -28% | -18% | 1434 | -30% | -33% | 18% of 1611 | +58225% |
| pass | 4230 | 4207 | -15% | -18% | 4114 | -19% | -42% | 3739 | -30% | -52% | 16% of 4213 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3437 | 3417 | -16% | -47% | 3312 | -28% | -59% | 2949 | -39% | -64% | 17% of 3421 | +107% |
| yes | 2406 | 2400 | -7% | -0% | 2368 | -14% | -3% | 2224 | -18% | -6% | 16% of 2403 | +38516% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3572 | 3548 | -13% | -40% | 3433 | -26% | -56% | 3045 | -37% | -61% | 20% of 3555 | +104% |
| yes | 2257 | 2255 | -10% | -1% | 2233 | -16% | -3% | 2114 | -20% | -7% | 11% of 2255 | +40843% |
