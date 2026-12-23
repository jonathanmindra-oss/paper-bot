# Coin tracker

Updated 2026-12-23 13:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16105 (each once, at first sight)
- Scam filter: 11255 pass, 4850 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4409 | 4407 | -17% | -5% | 4386 | -29% | -24% | 4270 | -32% | -36% | 21% of 4407 | +20834% |
| soltracker | 10733 | 10706 | -18% | -51% | 10626 | -30% | -60% | 10199 | -33% | -64% | 16% of 10713 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16105 | 16072 | -17% | -41% | 15971 | -29% | -57% | 15434 | -33% | -62% | 18% of 16083 | +5796% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4850 | 4840 | -12% | -35% | 4806 | -38% | -60% | 4609 | -39% | -65% | 23% of 4844 | +19053% |
| pass | 11255 | 11232 | -19% | -42% | 11165 | -26% | -55% | 10825 | -30% | -61% | 16% of 11239 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12149 | 12120 | -19% | -51% | 12030 | -32% | -61% | 11577 | -35% | -65% | 17% of 12128 | +105% |
| yes | 3956 | 3952 | -10% | -1% | 3941 | -23% | -8% | 3857 | -26% | -15% | 23% of 3955 | +23174% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11670 | 11639 | -17% | -48% | 11559 | -30% | -59% | 11138 | -33% | -63% | 17% of 11650 | +105% |
| yes | 4409 | 4407 | -17% | -5% | 4386 | -29% | -24% | 4270 | -32% | -36% | 21% of 4407 | +20834% |
