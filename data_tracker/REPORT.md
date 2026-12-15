# Coin tracker

Updated 2026-12-15 18:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11393 (each once, at first sight)
- Scam filter: 8189 pass, 3204 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3502 | 3494 | -14% | -2% | 3472 | -25% | -10% | 3387 | -29% | -19% | 18% of 3494 | +26296% |
| soltracker | 6872 | 6838 | -19% | -51% | 6741 | -32% | -61% | 6376 | -36% | -65% | 16% of 6842 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11393 | 11347 | -17% | -34% | 11228 | -29% | -54% | 10780 | -33% | -60% | 18% of 11355 | +8198% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3204 | 3184 | -11% | -18% | 3134 | -38% | -58% | 2976 | -39% | -63% | 23% of 3185 | +29158% |
| pass | 8189 | 8163 | -19% | -37% | 8094 | -26% | -54% | 7804 | -31% | -59% | 16% of 8170 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8052 | 8016 | -20% | -51% | 7910 | -33% | -61% | 7527 | -37% | -65% | 17% of 8021 | +100% |
| yes | 3341 | 3331 | -8% | -1% | 3318 | -20% | -5% | 3253 | -24% | -11% | 21% of 3334 | +27510% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7865 | 7827 | -17% | -47% | 7730 | -31% | -58% | 7367 | -36% | -63% | 18% of 7835 | +99% |
| yes | 3502 | 3494 | -14% | -2% | 3472 | -25% | -10% | 3387 | -29% | -19% | 18% of 3494 | +26296% |
