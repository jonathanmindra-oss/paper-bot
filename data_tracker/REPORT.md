# Coin tracker

Updated 2026-12-30 20:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20565 (each once, at first sight)
- Scam filter: 14028 pass, 6537 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5314 | 5305 | -18% | -11% | 5269 | -31% | -40% | 5182 | -35% | -57% | 23% of 5305 | +18075% |
| soltracker | 14342 | 14325 | -20% | -51% | 14215 | -34% | -60% | 13899 | -37% | -64% | 16% of 14332 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20565 | 20535 | -18% | -44% | 20390 | -32% | -58% | 19990 | -36% | -63% | 18% of 20546 | +4743% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6537 | 6527 | -15% | -41% | 6479 | -40% | -61% | 6342 | -43% | -65% | 23% of 6531 | +14158% |
| pass | 14028 | 14008 | -20% | -44% | 13911 | -29% | -56% | 13648 | -32% | -62% | 16% of 14015 | +358% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 15989 | 15969 | -21% | -51% | 15850 | -35% | -61% | 15510 | -38% | -65% | 17% of 15977 | +98% |
| yes | 4576 | 4566 | -11% | -2% | 4540 | -24% | -12% | 4480 | -28% | -21% | 25% of 4569 | +20962% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15225 | 15204 | -19% | -48% | 15095 | -33% | -59% | 14782 | -36% | -63% | 17% of 15215 | +99% |
| yes | 5314 | 5305 | -18% | -11% | 5269 | -31% | -40% | 5182 | -35% | -57% | 23% of 5305 | +18075% |
