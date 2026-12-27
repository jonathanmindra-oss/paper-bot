# Coin tracker

Updated 2026-12-27 22:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18808 (each once, at first sight)
- Scam filter: 12925 pass, 5883 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4936 | 4932 | -18% | -8% | 4903 | -30% | -33% | 4825 | -35% | -49% | 22% of 4932 | +18646% |
| soltracker | 12941 | 12904 | -19% | -51% | 12792 | -33% | -60% | 12466 | -36% | -64% | 16% of 12911 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18808 | 18763 | -18% | -44% | 18625 | -31% | -57% | 18227 | -35% | -63% | 18% of 18774 | +4982% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5883 | 5869 | -14% | -40% | 5806 | -40% | -61% | 5671 | -42% | -65% | 23% of 5873 | +15788% |
| pass | 12925 | 12894 | -20% | -44% | 12819 | -28% | -56% | 12556 | -32% | -61% | 16% of 12901 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14499 | 14461 | -20% | -51% | 14342 | -34% | -61% | 13990 | -37% | -65% | 17% of 14469 | +101% |
| yes | 4309 | 4302 | -10% | -2% | 4283 | -23% | -10% | 4237 | -28% | -19% | 24% of 4305 | +21331% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13846 | 13805 | -18% | -49% | 13696 | -32% | -59% | 13376 | -35% | -63% | 17% of 13816 | +101% |
| yes | 4936 | 4932 | -18% | -8% | 4903 | -30% | -33% | 4825 | -35% | -49% | 22% of 4932 | +18646% |
