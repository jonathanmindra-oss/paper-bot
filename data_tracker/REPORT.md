# Coin tracker

Updated 2026-12-31 03:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 20742 (each once, at first sight)
- Scam filter: 14158 pass, 6584 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 5358 | 5355 | -18% | -12% | 5321 | -31% | -41% | 5229 | -35% | -58% | 23% of 5355 | +17900% |
| soltracker | 14479 | 14452 | -20% | -51% | 14358 | -34% | -60% | 14037 | -37% | -64% | 16% of 14459 | +101% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 20742 | 20708 | -19% | -44% | 20583 | -32% | -58% | 20174 | -36% | -63% | 18% of 20719 | +4700% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 6584 | 6573 | -15% | -41% | 6541 | -40% | -60% | 6399 | -43% | -65% | 23% of 6577 | +14025% |
| pass | 14158 | 14135 | -20% | -44% | 14042 | -29% | -56% | 13775 | -33% | -62% | 16% of 14142 | +355% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 16134 | 16108 | -21% | -51% | 16005 | -35% | -60% | 15658 | -38% | -65% | 17% of 16116 | +98% |
| yes | 4608 | 4600 | -11% | -2% | 4578 | -24% | -12% | 4516 | -28% | -21% | 25% of 4603 | +20789% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 15358 | 15327 | -19% | -48% | 15236 | -33% | -58% | 14919 | -36% | -63% | 17% of 15338 | +98% |
| yes | 5358 | 5355 | -18% | -12% | 5321 | -31% | -41% | 5229 | -35% | -58% | 23% of 5355 | +17900% |
