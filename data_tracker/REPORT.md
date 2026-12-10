# Coin tracker

Updated 2026-12-10 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8476 (each once, at first sight)
- Scam filter: 6232 pass, 2244 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 2880 | 2871 | -13% | -1% | 2833 | -20% | -6% | 2741 | -24% | -11% | 15% of 2871 | +32211% |
| soltracker | 4547 | 4518 | -17% | -49% | 4383 | -29% | -60% | 4067 | -32% | -64% | 15% of 4521 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8476 | 8434 | -15% | -22% | 8265 | -26% | -49% | 7862 | -29% | -55% | 18% of 8441 | +11102% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2244 | 2233 | -6% | -4% | 2196 | -33% | -40% | 2101 | -33% | -54% | 22% of 2234 | +41562% |
| pass | 6232 | 6201 | -18% | -29% | 6069 | -23% | -50% | 5761 | -28% | -56% | 16% of 6207 | +78% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 5578 | 5546 | -18% | -48% | 5402 | -30% | -60% | 5055 | -33% | -64% | 17% of 5550 | +100% |
| yes | 2898 | 2888 | -8% | -1% | 2863 | -17% | -3% | 2807 | -22% | -8% | 20% of 2891 | +31869% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5570 | 5537 | -15% | -42% | 5406 | -28% | -56% | 5095 | -32% | -61% | 19% of 5544 | +98% |
| yes | 2880 | 2871 | -13% | -1% | 2833 | -20% | -6% | 2741 | -24% | -11% | 15% of 2871 | +32211% |
