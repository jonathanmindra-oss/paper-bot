# Coin tracker

Updated 2026-12-15 18:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11390 (each once, at first sight)
- Scam filter: 8187 pass, 3203 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3499 | 3493 | -14% | -2% | 3470 | -25% | -10% | 3384 | -29% | -19% | 18% of 3493 | +26311% |
| soltracker | 6872 | 6838 | -19% | -51% | 6741 | -32% | -61% | 6361 | -36% | -65% | 16% of 6842 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11390 | 11346 | -17% | -34% | 11226 | -29% | -54% | 10762 | -33% | -60% | 18% of 11354 | +8200% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3203 | 3184 | -11% | -18% | 3134 | -38% | -58% | 2971 | -39% | -63% | 23% of 3185 | +29158% |
| pass | 8187 | 8162 | -19% | -37% | 8092 | -26% | -54% | 7791 | -31% | -59% | 16% of 8169 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 8051 | 8015 | -20% | -51% | 7909 | -33% | -61% | 7511 | -37% | -65% | 17% of 8020 | +100% |
| yes | 3339 | 3331 | -8% | -1% | 3317 | -20% | -5% | 3251 | -24% | -11% | 21% of 3334 | +27518% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7865 | 7827 | -17% | -47% | 7730 | -31% | -58% | 7352 | -36% | -63% | 18% of 7835 | +99% |
| yes | 3499 | 3493 | -14% | -2% | 3470 | -25% | -10% | 3384 | -29% | -19% | 18% of 3493 | +26311% |
