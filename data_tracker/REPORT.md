# Coin tracker

Updated 2026-12-30 21:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20604 (each once, at first sight)
- Scam filter: 14053 pass, 6551 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5323 | 5315 | -18% | -11% | 5277 | -31% | -40% | 5189 | -35% | -57% | 23% of 5315 | +18048% |
| soltracker | 14373 | 14348 | -20% | -51% | 14235 | -34% | -60% | 13928 | -37% | -64% | 16% of 14355 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20604 | 20567 | -18% | -44% | 20417 | -32% | -58% | 20026 | -36% | -63% | 18% of 20578 | +4737% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6551 | 6538 | -15% | -40% | 6487 | -40% | -61% | 6354 | -43% | -65% | 23% of 6542 | +14140% |
| pass | 14053 | 14029 | -20% | -44% | 13930 | -29% | -56% | 13672 | -32% | -62% | 16% of 14036 | +357% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16023 | 15994 | -21% | -51% | 15873 | -35% | -61% | 15539 | -38% | -65% | 17% of 16002 | +99% |
| yes | 4581 | 4573 | -11% | -2% | 4544 | -24% | -12% | 4487 | -28% | -21% | 25% of 4576 | +20944% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15255 | 15226 | -19% | -48% | 15114 | -33% | -59% | 14811 | -36% | -63% | 17% of 15237 | +99% |
| yes | 5323 | 5315 | -18% | -11% | 5277 | -31% | -40% | 5189 | -35% | -57% | 23% of 5315 | +18048% |
