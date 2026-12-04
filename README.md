# Strategy Arena: an intraday quant trading system

A Python system that runs **seven intraday trading strategies side by side on live market
data**. Each strategy trades its own simulated account, and the best performer over the last
10 days is promoted each morning to trade a real brokerage **paper** account. It includes a
walk-forward backtester, broker-side risk controls, a self-learning trade filter and a live web dashboard.

![dashboard](dashboard.png)

## Why I built it
I wanted to test a claim from a professional futures trader: that day trading is a game of
anticipating market makers, so you buy *before* the breakout, catch the first bounce, and don't
chase. I turned those ideas into code, then put them against standard quant strategies to see which,
if any, actually make money after costs.

## Architecture
```mermaid
flowchart LR
    A[Live 1-min bars<br/>Yahoo / Alpaca] --> B[7 strategies]
    B --> C[Simulated account<br/>per strategy]
    C --> D[Daily champion<br/>best 10-day P&L]
    D --> E[Alpaca paper account<br/>bracket orders]
    C --> F[Closed trades]
    F --> G[Online learning filter]
    G --> B
    F --> H[Post-trade review<br/>+ daily history]
    H --> I[Web dashboard]
```

| Component | File | What it does |
|---|---|---|
| Strategy engine | `bot/strategy.py` | ATR, VWAP, volume profile; shared stop / target / time-stop exit logic |
| Strategies | `bot/quant.py` | Game Theory, Mean Reversion, Momentum (opening-range breakout), Trend Pullback, RSI(2) Dip, VWAP Reclaim, Squeeze Breakout |
| Arena | `bot/arena.py` | Per-strategy simulated accounts, daily champion selection, day-by-day history |
| Live runner | `bot/run.py` | Event loop, position sizing, risk limits, broker routing |
| Broker | `bot/alpaca_broker.py` | Bracket orders (stop-loss held at the broker), orphan-position cleanup |
| Learning filter | `bot/learner.py` | Online logistic regression on 12 setup features; skips setups predicted to lose |
| Backtester | `bot/backtest.py` | Train/test split, parameter grid search, 1/5/15-minute bar comparison, buy-and-hold benchmark |
| Dashboard | `bot/dashboard.py` | Dependency-free web UI: leaderboard, charts, trade explanations, history |

## Risk management
- **Volatility-based sizing:** shares = (equity × risk %) ÷ (entry − stop), so every losing trade costs about the same.
- **Broker-side stops:** bracket orders keep the stop-loss at the broker even if the program crashes.
- **Hard limits:** long only, capped position size, a daily loss limit, a trade cap, no new entries near the open or close, and flat before the close.
- **Champion gate:** in normal mode, no strategy trades the brokerage account unless it's profitable over the last 10 days.
- **Paper only:** the order endpoint is hard-coded to Alpaca's paper server.

## Results so far (honest)
- On **synthetic data** every strategy looked very profitable, because the data was generated with the patterns the strategies look for. Testing on real data matters.
- On **~3 weeks of real market data (~350 simulated trades)**, **every strategy lost money**. 1-minute crypto trading was structurally unprofitable: a 0.5% round-trip fee was larger than the typical profit target.
- The champion gate kept the brokerage account from trading any of them.

## Bugs found and fixed (selected)
| Problem | Cause | Fix |
|---|---|---|
| Bot fired 5 trades in 20 s at startup | Acted on hours-old bars while catching up on the day | Warm-up phase: learn from old bars, trade only new ones |
| Crypto stop orders rejected | The broker takes fees out of the coins, so the held quantity was below the order quantity | Read the actual position size before placing the stop; flatten if the stop fails |
| Learning filter blocked every trade for 2 weeks | Trained mostly on fee-dominated crypto losses, so it predicted "everything loses" | Removed crypto from scoring, reset the models, added 25% exploration |
| Account drifted down while "sitting out" | A leftover position from an earlier bug had no stop | Startup reconciliation closes positions the bot didn't open |

## Run it
```bash
pip install -r requirements.txt
python -m bot.run --replay               # replay today's market with fake money, dashboard at localhost:8000
python -m bot.backtest                   # 360-day backtest (needs free Alpaca paper keys)
python -m bot.run --broker alpaca        # live paper trading
```
Full setup instructions for Mac and Windows are in [SETUP.md](SETUP.md).

## What I learned
- Simple intraday rules rarely beat costs; a strategy has to be judged against buy-and-hold.
- Backtests need held-out data, because any rule looks good on the data it was tuned on.
- Most of the real engineering work is in failure handling: stale data, partial fills, fees, crashes and state recovery.

*Educational project. Not investment advice.*
