# Coin tracker

Updated 2026-12-23 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 16008 (each once, at first sight)
- Scam filter: 11191 pass, 4817 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4392 | 4387 | -17% | -5% | 4373 | -29% | -24% | 4255 | -32% | -36% | 21% of 4387 | +20896% |
| soltracker | 10653 | 10624 | -18% | -51% | 10531 | -30% | -60% | 10113 | -33% | -64% | 16% of 10631 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 16008 | 15970 | -17% | -41% | 15864 | -29% | -57% | 15335 | -33% | -62% | 18% of 15981 | +5835% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4817 | 4806 | -13% | -36% | 4774 | -38% | -60% | 4578 | -39% | -65% | 23% of 4810 | +19180% |
| pass | 11191 | 11164 | -19% | -42% | 11090 | -26% | -55% | 10757 | -30% | -61% | 16% of 11171 | +88% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 12061 | 12029 | -19% | -51% | 11929 | -32% | -61% | 11488 | -35% | -65% | 17% of 12037 | +105% |
| yes | 3947 | 3941 | -10% | -1% | 3935 | -22% | -8% | 3847 | -26% | -15% | 23% of 3944 | +23209% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 11590 | 11557 | -17% | -48% | 11465 | -30% | -59% | 11054 | -33% | -63% | 17% of 11568 | +105% |
| yes | 4392 | 4387 | -17% | -5% | 4373 | -29% | -24% | 4255 | -32% | -36% | 21% of 4387 | +20896% |
