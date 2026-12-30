# Trading bot report - 2026-12-30

Mode: **aggressive** · generated 2026-12-30 16:44 ET

## Account

| | |
|---|---|
| Alpaca paper equity | **$98,370.18** |
| Total P&L since start ($100k) | **-$1,629.82** (-1.63%) |
| Account Sharpe (daily, annualized) | n/a (1/5 days) |
| Account max drawdown (tracked days) | -$262.02 |
| Today's real-account P&L (closed trades) | -$272.02 |
| Real trades today | 2 closed, 0 won |
| Champion today | VWAP Reclaim |

Why: VWAP Reclaim made $+137 over the last 4 days (17 simulated trades, 71% won) - best of all strategies

## Real-account trades

| Time | Symbol | Strategy | Side | Qty | Price | P&L | Reason |
|---|---|---|---|---|---|---|---|
| 10:21 | TQQQ | VWAP Reclaim | BUY | 922 | 53.47 |  | Price spent 15 of the last 15 minutes below VWAP (53.45), then closed back above it on 2.2x volume. Institutions benchmark to VWAP, so a rec |
| 10:21 | UPRO | VWAP Reclaim | BUY | 394 | 124.90 |  | Price spent 15 of the last 15 minutes below VWAP (124.84), then closed back above it on 3.3x volume. Institutions benchmark to VWAP, so a re |
| 10:26 | UPRO | VWAP Reclaim | EXIT | 394 | 124.66 | -$105.43 | stop |
| 10:27 | TQQQ | VWAP Reclaim | EXIT | 922 | 53.29 | -$166.59 | shakeout time-stop |

## Strategy leaderboard (simulated, ETFs/stocks only)

Sharpe = annualized, from daily P&L on a $100k simulated account, over 7 days.

| Strategy | Today | Trades | Win % | Last 10 days | 10-day trades | All days P&L | Sharpe | Max DD |
|---|---|---|---|---|---|---|---|---|
| Momentum | +$0.00 | 0 | - | -$52.77 | 13 | -$52.77 | -4.04 | -$74 |
| Squeeze Breakout | +$0.00 | 0 | - | -$96.57 | 8 | -$96.57 | -5.14 | -$130 |
| Mean Reversion | +$0.00 | 0 | - | -$134.11 | 28 | -$134.11 | -10.58 | -$134 |
| VWAP Reclaim | -$275.97 | 2 | 0% | -$139.30 | 19 | -$139.30 | -2.51 | -$309 |
| RSI Dip | +$0.00 | 0 | - | -$180.38 | 48 | -$180.38 | -9.88 | -$195 |
| Game Theory | +$100.20 | 14 | 57% | -$457.44 | 81 | -$457.44 | -6.01 | -$558 |
| Trend Pullback | +$0.00 | 0 | - | -$936.81 | 73 | -$936.81 | -12.13 | -$937 |

## Recent days

| Date | Champion | Real P&L | Best strategy |
|---|---|---|---|
| 2026-12-30 | VWAP Reclaim | -$272.02 | Game Theory |
| 2026-12-29 | VWAP Reclaim | +$0.00 | Momentum |
| 2026-12-28 | backfill | +$0.00 | Trend Pullback |
| 2026-12-24 | backfill | +$0.00 | RSI Dip |
| 2026-12-23 | backfill | +$0.00 | Game Theory |
| 2026-12-22 | backfill | +$0.00 | VWAP Reclaim |
| 2026-12-21 | backfill | +$0.00 | VWAP Reclaim |
