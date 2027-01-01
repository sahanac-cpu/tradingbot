# Trading bot report - 2027-01-01

Mode: **aggressive** · generated 2027-01-01 16:23 ET

## Account

| | |
|---|---|
| Alpaca paper equity | **$98,368.14** |
| Total P&L since start ($100k) | **-$1,631.86** (-1.63%) |
| Account Sharpe (daily, annualized) | n/a (3/5 days) |
| Account max drawdown (tracked days) | -$264.06 |
| Today's real-account P&L (closed trades) | +$138.92 |
| Real trades today | 1 closed, 1 won |
| Champion today | VWAP Reclaim |

Why: VWAP Reclaim made $-43 over the last 6 days (21 simulated trades, 62% won) - best of all strategies

## Real-account trades

| Time | Symbol | Strategy | Side | Qty | Price | P&L | Reason |
|---|---|---|---|---|---|---|---|
| 15:12 | TNA | VWAP Reclaim | BUY | 1102 | 44.61 |  | Price spent 15 of the last 15 minutes below VWAP (44.61), then closed back above it on 4.8x volume. Institutions benchmark to VWAP, so a rec |
| 15:18 | TNA | VWAP Reclaim | EXIT | 1102 | 44.74 | +$138.92 | momentum stalled - take the money |

## Strategy leaderboard (simulated, ETFs/stocks only)

Sharpe = annualized, from daily P&L on a $100k simulated account, over 9 days.

| Strategy | Today | Trades | Win % | Last 10 days | 10-day trades | All days P&L | Sharpe | Max DD |
|---|---|---|---|---|---|---|---|---|
| VWAP Reclaim | +$141.32 | 1 | 100% | +$98.41 | 22 | +$98.41 | 1.38 | -$309 |
| Momentum | +$0.00 | 0 | - | -$52.77 | 13 | -$52.77 | -3.60 | -$74 |
| Squeeze Breakout | +$0.00 | 0 | - | -$96.57 | 8 | -$96.57 | -4.56 | -$130 |
| RSI Dip | +$0.00 | 0 | - | -$253.81 | 49 | -$253.81 | -11.04 | -$254 |
| Mean Reversion | -$160.70 | 2 | 0% | -$424.63 | 32 | -$424.63 | -12.20 | -$425 |
| Game Theory | -$200.32 | 5 | 40% | -$923.61 | 92 | -$923.61 | -9.72 | -$924 |
| Trend Pullback | -$633.30 | 10 | 40% | -$2,341.65 | 93 | -$2,341.65 | -14.00 | -$2,342 |

## Trade reviews (real account)

- **TNA** 15:12-15:18 [good] +$141.32: Worked as designed: entry signal, then the target was hit.

## Recent days

| Date | Champion | Real P&L | Best strategy |
|---|---|---|---|
| 2027-01-01 | VWAP Reclaim | +$138.92 | VWAP Reclaim |
| 2026-12-31 | Momentum | +$0.00 | VWAP Reclaim |
| 2026-12-30 | VWAP Reclaim | -$272.02 | Game Theory |
| 2026-12-29 | VWAP Reclaim | +$0.00 | Momentum |
| 2026-12-28 | backfill | +$0.00 | Trend Pullback |
| 2026-12-24 | backfill | +$0.00 | RSI Dip |
| 2026-12-23 | backfill | +$0.00 | Game Theory |
| 2026-12-22 | backfill | +$0.00 | VWAP Reclaim |
| 2026-12-21 | backfill | +$0.00 | VWAP Reclaim |
