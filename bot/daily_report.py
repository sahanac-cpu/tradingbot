"""Daily report: writes reports/YYYY-MM-DD.md and reports/latest.md and pushes them to GitHub,
so the bot's results can be read from anywhere (including by an assistant with repo access).

The live bot runs this automatically at 4:05 PM ET on weekdays. To run it by hand:

    python -m bot.daily_report              # normal mode
    python -m bot.daily_report --aggressive # aggressive mode
    python -m bot.daily_report --no-push    # write the files only
"""
from __future__ import annotations
import os, subprocess, sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from . import arena
from .quant import STRATEGIES

ET = ZoneInfo("America/New_York")
START_CASH = 100_000.0
GIT_ID = ["-c", "user.name=sahanac-cpu",
          "-c", "user.email=248069841+sahanac-cpu@users.noreply.github.com"]


def _money(x):
    return f"{'-' if x < 0 else '+'}${abs(x):,.2f}"


def sharpe(daily_pnl, capital=START_CASH):
    """Annualized Sharpe ratio of daily P&L (risk-free rate taken as 0). None if too few days."""
    r = [p / capital for p in daily_pnl]
    if len(r) < 5:
        return None
    m = sum(r) / len(r)
    sd = (sum((x - m) ** 2 for x in r) / (len(r) - 1)) ** 0.5
    return None if sd == 0 else m / sd * 252 ** 0.5


def max_drawdown(daily_pnl):
    eq = peak = dd = 0.0
    for p in daily_pnl:
        eq += p; peak = max(peak, eq); dd = max(dd, peak - eq)
    return dd


def _equity_log(day, equity):
    """Keep one equity value per day in history/equity.csv; return the daily P&L series."""
    path = os.path.join(arena.HIST, "equity.csv")
    rows = {}
    if os.path.exists(path):
        for line in open(path):
            d_, _, v = line.strip().partition(",")
            if d_ and v:
                rows[d_] = float(v)
    if equity is not None:
        rows[day] = equity
        os.makedirs(arena.HIST, exist_ok=True)
        with open(path, "w") as f:
            f.writelines(f"{k},{v:.2f}\n" for k, v in sorted(rows.items()))
    vals = [v for _, v in sorted(rows.items())]
    return [b - a for a, b in zip(vals, vals[1:])]


def _fmt_sharpe(x, n):
    if x is not None:
        return f"{x:.2f}"
    return f"n/a ({n}/5 days)" if n < 5 else "n/a (no variation)"


def build(day, mode):
    """Markdown report for `day` (YYYY-MM-DD), read from history/ in the current folder."""
    d = arena.load_day(day) or {}
    if not d.get("champion"):   # no trades saved yet today: show who the bot picked
        champ, _, note = arena.pick_champion(day, allow_losing=(mode == "aggressive"))
        d.setdefault("champion", champ); d.setdefault("champion_note", note)
        d["champion"] = d["champion"] or champ
    trades = d.get("trades", [])
    real = [t for t in trades if t.get("account") == "real"]
    real_ex = [t for t in real if t["side"] == "EXIT"]
    day_pnl = sum(t["pnl"] for t in real_ex)
    lines = [f"# Trading bot report - {day}", "",
             f"Mode: **{mode}** · generated {datetime.now(ET):%Y-%m-%d %H:%M} ET", ""]

    equity = None
    try:
        from .envfile import load
        load()
        if os.environ.get("APCA_API_KEY_ID"):
            from .alpaca_broker import account
            equity = float(account()["equity"])
    except Exception as e:
        lines += [f"_Could not read the Alpaca account: {e}_", ""]
    lines += ["## Account", "", "| | |", "|---|---|"]
    if equity is not None:
        lines += [f"| Alpaca paper equity | **${equity:,.2f}** |",
                  f"| Total P&L since start ($100k) | **{_money(equity - START_CASH)}** "
                  f"({(equity / START_CASH - 1) * 100:+.2f}%) |"]
    acct = _equity_log(day, equity)
    lines += [f"| Account Sharpe (daily, annualized) | {_fmt_sharpe(sharpe(acct), len(acct))} |",
              f"| Account max drawdown (tracked days) | -${max_drawdown(acct):,.2f} |",
              f"| Today's real-account P&L (closed trades) | {_money(day_pnl)} |",
              f"| Real trades today | {len(real_ex)} closed, {sum(t['pnl'] > 0 for t in real_ex)} won |",
              f"| Champion today | {d.get('champion') or 'none - sat out'} |", ""]
    if d.get("champion_note"):
        lines += [f"Why: {d['champion_note']}", ""]

    lines += ["## Real-account trades", ""]
    if real:
        lines += ["| Time | Symbol | Strategy | Side | Qty | Price | P&L | Reason |", "|---|---|---|---|---|---|---|---|"]
        for t in real:
            pnl = _money(t["pnl"]) if t["side"] == "EXIT" else ""
            why = (t.get("why") or t.get("reason") or "").replace("|", "/")[:140]
            lines.append(f"| {t['t']} | {t['sym']} | {t['strategy']} | {t['side']} | {t['qty']:g} | "
                         f"{t['px']:,.2f} | {pnl} | {why} |")
    else:
        lines.append("No real trades today.")
    lines.append("")

    today = arena.arena_stats(trades)
    ten = arena.score_table((datetime.strptime(day, "%Y-%m-%d") + timedelta(days=1)).date())
    series = {C.name: [] for C in STRATEGIES}           # daily simulated P&L, every saved day
    for d_ in [x for x in arena.all_days() if x <= day]:
        st_ = arena.arena_stats((arena.load_day(d_) or {}).get("trades", []))
        for n_ in series:
            series[n_].append(st_.get(n_, {"pnl": 0})["pnl"])
    lines += ["## Strategy leaderboard (simulated, ETFs/stocks only)", "",
              f"Sharpe = annualized, from daily P&L on a $100k simulated account, over {len(series[STRATEGIES[0].name])} days.", "",
              "| Strategy | Today | Trades | Win % | Last 10 days | 10-day trades | All days P&L | Sharpe | Max DD |",
              "|---|---|---|---|---|---|---|---|---|"]
    for C in sorted(STRATEGIES, key=lambda C: -ten[C.name]["pnl"]):
        n, t, tt = C.name, today.get(C.name, {"pnl": 0, "n": 0, "wins": 0}), ten[C.name]
        win = f"{100 * t['wins'] / t['n']:.0f}%" if t["n"] else "-"
        sr = series[n]
        lines.append(f"| {n} | {_money(t['pnl'])} | {t['n']} | {win} | {_money(tt['pnl'])} | {tt['n']} | "
                     f"{_money(sum(sr))} | {_fmt_sharpe(sharpe(sr), len(sr))} | -${max_drawdown(sr):,.0f} |")
    lines.append("")

    reviews = [r for r in d.get("reviews", []) if r.get("real")]
    if reviews:
        lines += ["## Trade reviews (real account)", ""]
        for r in reviews:
            lines.append(f"- **{r['sym']}** {r.get('t_in', '')}-{r.get('t_out', '')} "
                         f"[{r['verdict']}] {_money(r['pnl'])}: {r['lesson']}")
        lines.append("")

    days = arena.summary()[-10:]
    if days:
        lines += ["## Recent days", "", "| Date | Champion | Real P&L | Best strategy |", "|---|---|---|---|"]
        for h in reversed(days):
            r = h.get("real") or {}
            lines.append(f"| {h['date']} | {h.get('champion') or ('backfill' if h['source'] == 'backfill' else 'sat out')} | "
                         f"{_money(r.get('pnl', 0))} | {h.get('best') or '-'} |")
        lines.append("")
    return "\n".join(lines)


def _repo_root():
    here = os.path.dirname(os.path.abspath(__file__))
    out = subprocess.run(["git", "-C", here, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return out.stdout.strip() if out.returncode == 0 else None


def publish(day, text, push=True, log=print):
    root = _repo_root()
    if not root:
        log("daily report: not inside a git repository, saved nothing")
        return False
    folder = os.path.join(root, "reports")
    os.makedirs(folder, exist_ok=True)
    for name in (f"{day}.md", "latest.md"):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(text)
    if not push:
        log(f"daily report written to {folder}")
        return True
    git = lambda *a: subprocess.run(["git", "-C", root, *GIT_ID, *a], capture_output=True, text=True, timeout=120)
    git("add", "reports")
    c = git("commit", "-m", f"Daily report {day}", "--", "reports")
    if c.returncode != 0 and "nothing to commit" not in (c.stdout + c.stderr):
        log(f"daily report: commit failed: {(c.stderr or c.stdout).strip()[:200]}")
        return False
    git("pull", "--rebase", "--autostash", "-q", "origin", "main")
    p = git("push", "origin", "HEAD:main")
    if p.returncode != 0:
        log(f"daily report: push failed (saved locally): {p.stderr.strip()[:200]}")
        return False
    log(f"daily report for {day} pushed to GitHub (reports/latest.md)")
    return True


def run(day=None, mode="normal", push=True, log=print):
    day = day or datetime.now(ET).strftime("%Y-%m-%d")
    try:
        return publish(day, build(day, mode), push, log)
    except Exception as e:          # never let reporting crash the trading bot
        log(f"daily report failed: {e}")
        return False


def main():
    aggressive = "--aggressive" in sys.argv
    if aggressive and os.path.isdir("aggressive"):
        os.chdir("aggressive")
    run(mode="aggressive" if aggressive else "normal", push="--no-push" not in sys.argv)


if __name__ == "__main__":
    main()
