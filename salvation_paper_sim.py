# -*- coding: utf-8 -*-
"""
PROJECT SALVATION - FREE CLOUD PAPER TRADER (no broker, no MetaTrader, nothing installed on your PC)

Runs on GitHub Actions (free) every hour. Pulls free hourly FX prices from Yahoo Finance, builds 4-hour UTC bars,
and simulates the frozen FX 50/50 strategy with the same cost model as the research. Results are committed back
to the repo in paper_trading/ (trades.csv, open_positions.csv, summary.md, state.json).

FROZEN RULES (forward test starts Monday 7 Dec 2026 00:00 UTC; do NOT change them during the test)
  REVERSAL : z = 6-bar log move / (120-bar std of 4h log returns, shifted 1 bar, x sqrt(6)).
             |z| >= 1.5 at a completed bar close -> trade AGAINST the move at the NEXT bar open, exit at the close
             of the 3rd bar held. No overlapping reversal trades per pair.
  TREND    : sign(close - close 90 bars ago) -> enter at the NEXT bar open, exit at the close of the 30th bar held.
  ENSEMBLE : 50% weight on each sleeve.
  WEEKEND  : any position is closed at the close of a bar ending Fri >= 20:00 UTC; no signals Fri 20:00 UTC -> Sunday.
  COSTS    : round-trip pips per pair (same as research), deducted from every trade.
Only COMPLETED 4h bars are used. Signal at bar t close -> fill at bar t+1 open. No look-ahead.
Missed runs are caught up automatically: every unprocessed completed bar is replayed in order.
"""
import json, os
from pathlib import Path
import numpy as np
import pandas as pd

PAIRS = {"EURUSD": "EURUSD=X", "GBPUSD": "GBPUSD=X", "AUDUSD": "AUDUSD=X", "NZDUSD": "NZDUSD=X",
         "USDJPY": "USDJPY=X", "USDCHF": "USDCHF=X", "USDCAD": "USDCAD=X"}
COST = {"EURUSD": 0.8, "USDJPY": 0.9, "GBPUSD": 1.1, "AUDUSD": 1.1, "USDCHF": 1.3, "USDCAD": 1.3, "NZDUSD": 1.4}
START_UTC = pd.Timestamp("2026-12-07 00:00", tz="UTC")
Z_ENTRY, MOVE_BARS, VOL_WIN, REV_HOLD = 1.5, 6, 120, 3
TREND_LOOK, TREND_HOLD = 90, 30
HOLD = {"REVERSAL": REV_HOLD, "TREND": TREND_HOLD}
WEIGHT = {"REVERSAL": 0.5, "TREND": 0.5}
OUT = Path(os.environ.get("SALVATION_OUT", "paper_trading"))


def fetch_h1(ticker: str) -> pd.DataFrame:
    import yfinance as yf
    df = yf.download(ticker, period="180d", interval="1h", progress=False, auto_adjust=False, threads=False)
    if df is None or df.empty:
        raise RuntimeError(f"no data for {ticker}")
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.rename(columns=str.lower)[["open", "high", "low", "close"]].astype(float).dropna()
    df.index = df.index.tz_localize("UTC") if df.index.tz is None else df.index.tz_convert("UTC")
    return df[~df.index.duplicated(keep="last")].sort_index()


def to_h4(h1: pd.DataFrame, now: pd.Timestamp) -> pd.DataFrame:
    g = h1.resample("4h", origin="epoch", label="left", closed="left")
    b = pd.DataFrame({"open": g["open"].first(), "high": g["high"].max(),
                      "low": g["low"].min(), "close": g["close"].last()}).dropna()
    b["end"] = b.index + pd.Timedelta(hours=4)
    return b[b["end"] <= now]                       # completed bars only


def is_weekend(end: pd.Timestamp) -> bool:
    return (end.dayofweek == 4 and end.hour >= 20) or end.dayofweek >= 5


def process_pair(name: str, bars: pd.DataFrame, st: dict, closed_rows: list) -> None:
    pip = 0.01 if name.endswith("JPY") else 0.0001
    c = bars["close"]
    lr = np.log(c).diff()
    vol = lr.rolling(VOL_WIN, min_periods=VOL_WIN).std().shift(1) * np.sqrt(MOVE_BARS)
    z = ((np.log(c) - np.log(c.shift(MOVE_BARS))) / vol).to_numpy(float)
    trend = np.sign((c - c.shift(TREND_LOOK)).to_numpy(float))
    ps = st.setdefault(name, {"last_end": None, "pos": {}, "pending": {}})
    last = pd.Timestamp(ps["last_end"]) if ps["last_end"] else START_UTC
    todo = np.flatnonzero(((bars["end"] > last) & (bars.index >= START_UTC)).to_numpy())
    for i in todo:
        row, t0, end = bars.iloc[i], bars.index[i], bars["end"].iloc[i]
        for sleeve, side in ps["pending"].items():                      # fills at this bar's open
            ps["pos"][sleeve] = {"side": side, "entry": float(row["open"]), "entry_time": str(t0), "bars": 0}
        ps["pending"] = {}
        closed_now = set()
        for sleeve, p in list(ps["pos"].items()):
            p["bars"] += 1
            reason = "WEEKEND" if is_weekend(end) else ("TIME" if p["bars"] >= HOLD[sleeve] else None)
            if reason:
                gross = (float(row["close"]) - p["entry"]) * p["side"] / pip
                closed_rows.append({"pair": name, "sleeve": sleeve, "side": "LONG" if p["side"] == 1 else "SHORT",
                                    "entry_time_utc": p["entry_time"], "exit_time_utc": str(end),
                                    "entry": p["entry"], "exit": float(row["close"]), "bars_held": p["bars"],
                                    "gross_pips": round(gross, 2), "cost_pips": COST[name],
                                    "net_pips": round(gross - COST[name], 2), "exit_reason": reason})
                del ps["pos"][sleeve]; closed_now.add(sleeve)
        if not is_weekend(end):                                          # signals at this bar's close
            if "REVERSAL" not in ps["pos"] and "REVERSAL" not in closed_now and np.isfinite(z[i]) and abs(z[i]) >= Z_ENTRY:
                ps["pending"]["REVERSAL"] = -1 if z[i] > 0 else 1
            if "TREND" not in ps["pos"] and "TREND" not in closed_now and np.isfinite(trend[i]) and trend[i] != 0:
                ps["pending"]["TREND"] = int(trend[i])
        ps["last_end"] = str(end)
    ps["last_close"] = float(c.iloc[-1]) if len(c) else None


def metrics(p: pd.Series) -> dict:
    w, l = p[p > 0], p[p <= 0]
    return {"trades": int(len(p)), "win_rate_%": round(100 * len(w) / len(p), 1) if len(p) else None,
            "avg_win_pips": round(w.mean(), 2) if len(w) else None,
            "avg_loss_pips": round(l.mean(), 2) if len(l) else None,
            "RR": round(w.mean() / abs(l.mean()), 2) if len(w) and len(l) and l.mean() != 0 else None,
            "profit_factor": round(w.sum() / abs(l.sum()), 2) if len(l) and l.sum() != 0 else None,
            "expectancy_pips": round(p.mean(), 2) if len(p) else None, "total_pips": round(p.sum(), 1)}


def write_reports(st: dict) -> None:
    tpath = OUT / "trades.csv"
    T = pd.read_csv(tpath) if tpath.exists() else pd.DataFrame()
    lines = ["# Project Salvation - FX 50/50 paper trading", "",
             f"Forward test start: {START_UTC:%Y-%m-%d %H:%M} UTC | updated: {pd.Timestamp.now(tz='UTC'):%Y-%m-%d %H:%M} UTC",
             "All figures NET of costs (pips).", ""]
    if T.empty:
        lines.append("No closed trades yet.")
    else:
        T["weighted_net_pips"] = T["net_pips"] * T["sleeve"].map(WEIGHT)
        rows = [{"group": s, **metrics(g["net_pips"])} for s, g in T.groupby("sleeve")]
        rows.append({"group": "ENSEMBLE (50/50 weighted)", **metrics(T["weighted_net_pips"])})
        lines += ["## By sleeve", "", pd.DataFrame(rows).to_markdown(index=False), "",
                  "## By pair (reversal)", "",
                  pd.DataFrame([{"pair": k, **metrics(g["net_pips"])} for k, g in
                                T[T["sleeve"] == "REVERSAL"].groupby("pair")]).to_markdown(index=False), "",
                  "## By month (ensemble weighted pips)", "",
                  T.groupby(pd.to_datetime(T["exit_time_utc"]).dt.strftime("%Y-%m"))["weighted_net_pips"]
                   .sum().round(1).to_frame().to_markdown()]
    op = []
    for pair, ps in st.items():
        pip = 0.01 if pair.endswith("JPY") else 0.0001
        for sleeve, p in ps.get("pos", {}).items():
            last = ps.get("last_close")
            op.append({"pair": pair, "sleeve": sleeve, "side": "LONG" if p["side"] == 1 else "SHORT",
                       "entry_time_utc": p["entry_time"], "entry": p["entry"], "bars_held": p["bars"],
                       "unrealised_gross_pips": round((last - p["entry"]) * p["side"] / pip, 1) if last else None})
    pd.DataFrame(op, columns=["pair", "sleeve", "side", "entry_time_utc", "entry", "bars_held",
                              "unrealised_gross_pips"]).to_csv(OUT / "open_positions.csv", index=False)
    lines += ["", f"## Open positions: {len(op)}"]
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")


def main(fetch=fetch_h1, now: pd.Timestamp | None = None) -> None:
    now = now or pd.Timestamp.now(tz="UTC")
    OUT.mkdir(parents=True, exist_ok=True)
    spath = OUT / "state.json"
    st = json.loads(spath.read_text()) if spath.exists() else {}
    closed: list = []
    for name, ticker in PAIRS.items():
        try:
            bars = to_h4(fetch(ticker), now)
        except Exception as exc:
            print(f"[SKIP] {name}: {exc}"); continue
        if len(bars) < VOL_WIN + MOVE_BARS + TREND_LOOK // 2:
            print(f"[SKIP] {name}: only {len(bars)} completed 4h bars"); continue
        process_pair(name, bars, st, closed)
    if closed:
        tpath = OUT / "trades.csv"
        pd.DataFrame(closed).to_csv(tpath, mode="a", header=not tpath.exists(), index=False)
    spath.write_text(json.dumps(st, indent=2))
    write_reports(st)
    print(f"[OK] {now:%Y-%m-%d %H:%M} UTC | closed this run: {len(closed)}")


if __name__ == "__main__":
    main()
