# Coin tracker

Updated 2026-12-14 13:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10647 (each once, at first sight)
- Scam filter: 7719 pass, 2928 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3353 | 3350 | -14% | -2% | 3331 | -24% | -9% | 3270 | -28% | -18% | 17% of 3350 | +27405% |
| soltracker | 6273 | 6253 | -18% | -51% | 6173 | -32% | -60% | 5783 | -36% | -65% | 15% of 6256 | +106% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10647 | 10620 | -16% | -31% | 10522 | -29% | -54% | 10076 | -33% | -59% | 18% of 10627 | +8742% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2928 | 2919 | -10% | -14% | 2885 | -37% | -56% | 2706 | -38% | -62% | 23% of 2920 | +31666% |
| pass | 7719 | 7701 | -18% | -35% | 7637 | -26% | -53% | 7370 | -31% | -59% | 16% of 7707 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7415 | 7394 | -19% | -50% | 7309 | -33% | -61% | 6912 | -37% | -65% | 17% of 7398 | +100% |
| yes | 3232 | 3226 | -8% | -1% | 3213 | -19% | -4% | 3164 | -24% | -10% | 21% of 3229 | +28406% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7268 | 7244 | -17% | -46% | 7165 | -31% | -58% | 6780 | -36% | -63% | 19% of 7251 | +99% |
| yes | 3353 | 3350 | -14% | -2% | 3331 | -24% | -9% | 3270 | -28% | -18% | 17% of 3350 | +27405% |
