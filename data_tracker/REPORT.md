# Coin tracker

Updated 2026-12-14 07:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10528 (each once, at first sight)
- Scam filter: 7642 pass, 2886 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3331 | 3326 | -14% | -2% | 3313 | -24% | -9% | 3249 | -28% | -18% | 17% of 3326 | +27554% |
| soltracker | 6175 | 6153 | -18% | -51% | 6085 | -32% | -61% | 5699 | -36% | -65% | 16% of 6156 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10528 | 10498 | -16% | -31% | 10417 | -29% | -54% | 9971 | -33% | -59% | 18% of 10505 | +8830% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2886 | 2872 | -9% | -12% | 2832 | -37% | -56% | 2673 | -38% | -62% | 23% of 2873 | +32259% |
| pass | 7642 | 7626 | -18% | -35% | 7585 | -26% | -53% | 7298 | -31% | -59% | 16% of 7632 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7312 | 7287 | -19% | -50% | 7217 | -33% | -61% | 6828 | -37% | -65% | 17% of 7291 | +101% |
| yes | 3216 | 3211 | -8% | -1% | 3200 | -19% | -4% | 3143 | -24% | -10% | 21% of 3214 | +28522% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7171 | 7146 | -16% | -46% | 7078 | -31% | -58% | 6696 | -36% | -63% | 19% of 7153 | +100% |
| yes | 3331 | 3326 | -14% | -2% | 3313 | -24% | -9% | 3249 | -28% | -18% | 17% of 3326 | +27554% |
