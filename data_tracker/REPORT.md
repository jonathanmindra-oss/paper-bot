# Coin tracker

Updated 2026-12-27 20:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 18723 (each once, at first sight)
- Scam filter: 12870 pass, 5853 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4926 | 4916 | -18% | -8% | 4887 | -30% | -33% | 4802 | -34% | -48% | 22% of 4916 | +18707% |
| soltracker | 12866 | 12828 | -19% | -51% | 12739 | -33% | -60% | 12401 | -36% | -64% | 16% of 12835 | +105% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 18723 | 18673 | -18% | -43% | 18557 | -31% | -57% | 18141 | -35% | -63% | 18% of 18684 | +5000% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 5853 | 5829 | -14% | -40% | 5781 | -40% | -61% | 5645 | -42% | -65% | 23% of 5833 | +15856% |
| pass | 12870 | 12844 | -20% | -44% | 12776 | -28% | -56% | 12496 | -32% | -61% | 16% of 12851 | +87% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 14425 | 14381 | -20% | -51% | 14282 | -34% | -61% | 13915 | -37% | -65% | 17% of 14389 | +101% |
| yes | 4298 | 4292 | -10% | -2% | 4275 | -23% | -10% | 4226 | -27% | -19% | 24% of 4295 | +21370% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 13771 | 13731 | -18% | -49% | 13644 | -32% | -59% | 13313 | -35% | -63% | 17% of 13742 | +101% |
| yes | 4926 | 4916 | -18% | -8% | 4887 | -30% | -33% | 4802 | -34% | -48% | 22% of 4916 | +18707% |
