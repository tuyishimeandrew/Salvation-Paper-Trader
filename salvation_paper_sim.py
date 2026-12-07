# -*- coding: utf-8 -*-
"""
PROJECT SALVATION - FREE CLOUD PAPER TRADER v3 (GitHub Actions + Yahoo Finance)

4-HOUR SLEEVES (Yahoo hourly -> 4h UTC bars)
  REVERSAL   : z = 6-bar log move / (120-bar std of 4h log returns, shifted 1 bar, x sqrt(6)).
               |z| >= 1.5 at bar close -> trade AGAINST the move at the NEXT bar open, exit at close of 3rd bar.
  TREND      : sign(close - close 90 bars ago) -> enter next bar open, exit at close of 30th bar.
  BASELINE   : 50/50 REVERSAL + TREND (frozen since 7 Dec 2026 00:00 UTC).
  REV_Z2     : REVERSAL with |z| >= 2.0.
  REV_SMART  : REVERSAL + early exit at the 20-bar average + stop at 2 x ATR(14).
  REV_NOROLL : REVERSAL but no entries signalled at the 20:00-24:00 UTC bar close.

15-MINUTE SLEEVE (Yahoo 15m bars)  -- added 7 Dec 2026, frozen, forward test starts 7 Dec 2026
  ASIA_BREAKOUT_30_45 on EURUSD, GBPUSD, USDJPY:
    Asia range  = high/low of the 15m bars starting 00:00 .. 06:45 UTC.
    Signal bar  = the completed 07:00-07:15 UTC bar. Close > Asia high -> BUY; close < Asia low -> SELL.
    Entry       = open of the 07:15 bar (next bar; no look-ahead). One trade per pair per day.
    Exits       = stop 30 pips, target 45 pips (R:R 1:1.5), else close of the 32nd bar held (15:15 UTC).
                  If one bar touches both stop and target, the STOP is assumed first (conservative).
                  A bar that opens through the stop fills at that open.
    Costs       = EURUSD 1.0, GBPUSD 1.4, USDJPY 1.0 pips round trip (same as the research).
    Data check  = day skipped if fewer than 24 of the 28 Asia bars, or the 07:00 or 07:15 bar, are missing.

All sleeves use completed bars only. Missed runs are replayed in order (results do not depend on run timing).
"""
import json, os
from pathlib import Path
import numpy as np
import pandas as pd

PAIRS = {"EURUSD": "EURUSD=X", "GBPUSD": "GBPUSD=X", "AUDUSD": "AUDUSD=X", "NZDUSD": "NZDUSD=X",
         "USDJPY": "USDJPY=X", "USDCHF": "USDCHF=X", "USDCAD": "USDCAD=X"}
COST = {"EURUSD": 0.8, "USDJPY": 0.9, "GBPUSD": 1.1, "AUDUSD": 1.1, "USDCHF": 1.3, "USDCAD": 1.3, "NZDUSD": 1.4}
START_UTC = pd.Timestamp("2026-12-07 00:00", tz="UTC")
MOVE_BARS, VOL_WIN, TREND_LOOK, ATR_WIN = 6, 120, 90, 14
SLEEVES = {
    "REVERSAL":   {"kind": "rev", "z": 1.5, "hold": 3},
    "TREND":      {"kind": "trend", "hold": 30},
    "REV_Z2":     {"kind": "rev", "z": 2.0, "hold": 3},
    "REV_SMART":  {"kind": "rev", "z": 1.5, "hold": 3, "stop_atr": 2.0, "mean_exit": 20},
    "REV_NOROLL": {"kind": "rev", "z": 1.5, "hold": 3, "skip_fill_hours": [20]},
}
ENSEMBLE = {"REVERSAL": 0.5, "TREND": 0.5}

ASIA_NAME = "ASIA_BREAKOUT_30_45"
ASIA_PAIRS = ["EURUSD", "GBPUSD", "USDJPY"]
ASIA_COST = {"EURUSD": 1.0, "GBPUSD": 1.4, "USDJPY": 1.0}
ASIA_START_DAY = pd.Timestamp("2026-12-07", tz="UTC")
ASIA_SL, ASIA_TP, ASIA_MAX_BARS = 30.0, 45.0, 32
ASIA_MIN_RANGE_BARS = 24

SLEEVE_ORDER = list(SLEEVES) + [ASIA_NAME]
OUT = Path(os.environ.get("SALVATION_OUT", "paper_trading"))


# ------------------------------------------------------------------ data
def fetch_yahoo(ticker: str, interval: str = "1h") -> pd.DataFrame:
    import yfinance as yf
    period = "180d" if interval == "1h" else "59d"
    df = yf.download(ticker, period=period, interval=interval, progress=False, auto_adjust=False, threads=False)
    if df is None or df.empty:
        raise RuntimeError(f"no {interval} data for {ticker}")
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
    return b[b["end"] <= now]


def is_weekend(end: pd.Timestamp) -> bool:
    return (end.dayofweek == 4 and end.hour >= 20) or end.dayofweek >= 5


def _pip(pair: str) -> float:
    return 0.01 if pair.endswith("JPY") else 0.0001


# ------------------------------------------------------------------ 4h sleeves
def _migrate(ps: dict) -> dict:
    """v1 state (pos/pending shared by REVERSAL+TREND) -> per-sleeve state."""
    if "sleeves" in ps:
        return ps
    sl = {}
    for s in ("REVERSAL", "TREND"):
        pend = (ps.get("pending") or {}).get(s)
        pos = (ps.get("pos") or {}).get(s)
        if pos is not None:
            pos = dict(pos, stop=None)
        sl[s] = {"last_end": ps.get("last_end"), "pos": pos,
                 "pending": None if pend is None else {"side": int(pend), "atr": None}}
    return {"sleeves": sl, "last_close": ps.get("last_close")}


def process_pair(name: str, bars: pd.DataFrame, ps: dict, closed_rows: list) -> None:
    pip = _pip(name)
    c, h, l, o = bars["close"], bars["high"], bars["low"], bars["open"]
    lr = np.log(c).diff()
    vol = lr.rolling(VOL_WIN, min_periods=VOL_WIN).std().shift(1) * np.sqrt(MOVE_BARS)
    z = ((np.log(c) - np.log(c.shift(MOVE_BARS))) / vol).to_numpy(float)
    trend = np.sign((c - c.shift(TREND_LOOK)).to_numpy(float))
    tr = pd.concat([h - l, (h - c.shift(1)).abs(), (l - c.shift(1)).abs()], axis=1).max(axis=1)
    atr = tr.rolling(ATR_WIN, min_periods=ATR_WIN).mean().to_numpy(float)
    sma = {n: c.rolling(n, min_periods=n).mean().to_numpy(float)
           for n in {s.get("mean_exit") for s in SLEEVES.values() if s.get("mean_exit")}}
    O, H, L, C = o.to_numpy(float), h.to_numpy(float), l.to_numpy(float), c.to_numpy(float)
    ends = bars["end"]
    for sname, cfg in SLEEVES.items():
        st = ps["sleeves"].setdefault(sname, {"last_end": None, "pos": None, "pending": None})
        last = pd.Timestamp(st["last_end"]) if st["last_end"] else START_UTC
        for i in np.flatnonzero(((ends > last) & (bars.index >= START_UTC)).to_numpy()):
            t0, end = bars.index[i], ends.iloc[i]
            if st["pending"] is not None:
                side, a = st["pending"]["side"], st["pending"]["atr"]
                stop = O[i] - side * cfg["stop_atr"] * a if cfg.get("stop_atr") and a else None
                st["pos"] = {"side": side, "entry": O[i], "entry_time": str(t0), "bars": 0, "stop": stop}
                st["pending"] = None
            closed_now = False
            p = st["pos"]
            if p is not None:
                p["bars"] += 1
                side, px, reason = p["side"], None, None
                if p.get("stop") is not None:
                    s = p["stop"]
                    if (side == 1 and O[i] <= s) or (side == -1 and O[i] >= s):
                        px, reason = O[i], "STOP_GAP"
                    elif (side == 1 and L[i] <= s) or (side == -1 and H[i] >= s):
                        px, reason = s, "STOP"
                if reason is None:
                    me = cfg.get("mean_exit")
                    if is_weekend(end):
                        px, reason = C[i], "WEEKEND"
                    elif me and np.isfinite(sma[me][i]) and ((side == 1 and C[i] >= sma[me][i]) or
                                                              (side == -1 and C[i] <= sma[me][i])):
                        px, reason = C[i], "MEAN"
                    elif p["bars"] >= cfg["hold"]:
                        px, reason = C[i], "TIME"
                if reason:
                    gross = (px - p["entry"]) * side / pip
                    closed_rows.append({"pair": name, "sleeve": sname, "side": "LONG" if side == 1 else "SHORT",
                                        "entry_time_utc": p["entry_time"], "exit_time_utc": str(end),
                                        "entry": p["entry"], "exit": float(px), "bars_held": p["bars"],
                                        "gross_pips": round(gross, 2), "cost_pips": COST[name],
                                        "net_pips": round(gross - COST[name], 2), "exit_reason": reason})
                    st["pos"], closed_now = None, True
            if st["pos"] is None and not closed_now and not is_weekend(end):
                side = 0
                if cfg["kind"] == "rev":
                    if np.isfinite(z[i]) and abs(z[i]) >= cfg["z"] and end.hour not in cfg.get("skip_fill_hours", []):
                        side = -1 if z[i] > 0 else 1
                elif np.isfinite(trend[i]):
                    side = int(trend[i])
                if side:
                    st["pending"] = {"side": side, "atr": float(atr[i]) if np.isfinite(atr[i]) else None}
            st["last_end"] = str(end)
    ps["last_close"] = float(C[-1]) if len(C) else None


# ------------------------------------------------------------------ Asia breakout (15m)
def asia_day(pair: str, m15: pd.DataFrame, day: pd.Timestamp) -> tuple[str, dict | None]:
    """Evaluate one UTC day. Returns (status, trade_row_or_None). Uses only bars of that day."""
    pip = _pip(pair)
    asia = m15[(m15.index >= day) & (m15.index < day + pd.Timedelta(hours=7))]
    t_sig, t_ent = day + pd.Timedelta(hours=7), day + pd.Timedelta(hours=7, minutes=15)
    if len(asia) < ASIA_MIN_RANGE_BARS or t_sig not in m15.index or t_ent not in m15.index:
        return "SKIP_DATA", None
    hi, lo = asia["high"].max(), asia["low"].min()
    sig_close = m15.at[t_sig, "close"]
    side = 1 if sig_close > hi else (-1 if sig_close < lo else 0)
    if side == 0:
        return "NO_SIGNAL", None
    path = m15[m15.index >= t_ent].iloc[:ASIA_MAX_BARS]
    entry = float(path["open"].iloc[0])
    stop, target = entry - side * ASIA_SL * pip, entry + side * ASIA_TP * pip
    px = reason = None
    for t, b in path.iterrows():
        if (side == 1 and b["open"] <= stop) or (side == -1 and b["open"] >= stop):
            px, reason = float(b["open"]), "STOP_GAP"
        else:
            s_hit = b["low"] <= stop if side == 1 else b["high"] >= stop
            t_hit = b["high"] >= target if side == 1 else b["low"] <= target
            if s_hit:
                px, reason = stop, "STOP" if not t_hit else "STOP_AMBIGUOUS"
            elif t_hit:
                px, reason = target, "TARGET"
        if reason:
            exit_t, held = t + pd.Timedelta(minutes=15), int(path.index.get_loc(t)) + 1
            break
    if reason is None:
        px, reason = float(path["close"].iloc[-1]), "TIME"
        exit_t, held = path.index[-1] + pd.Timedelta(minutes=15), len(path)
    gross = (px - entry) * side / pip
    return "TRADE", {"pair": pair, "sleeve": ASIA_NAME, "side": "LONG" if side == 1 else "SHORT",
                     "entry_time_utc": str(t_ent), "exit_time_utc": str(exit_t), "entry": entry, "exit": float(px),
                     "bars_held": held, "gross_pips": round(gross, 2), "cost_pips": ASIA_COST[pair],
                     "net_pips": round(gross - ASIA_COST[pair], 2), "exit_reason": reason}


def process_asia(now: pd.Timestamp, fetch, closed_rows: list) -> None:
    spath = OUT / "asia_state.json"
    st = json.loads(spath.read_text()) if spath.exists() else {}
    log_path = OUT / "asia_days.csv"
    day_rows = []
    # a day is final once its last possible exit bar (15:00-15:15 UTC) has completed
    last_final = (now - pd.Timedelta(hours=15, minutes=15)).floor("D")
    for pair in ASIA_PAIRS:
        done = pd.Timestamp(st[pair]) if pair in st else ASIA_START_DAY - pd.Timedelta(days=1)
        days = [d for d in pd.date_range(done + pd.Timedelta(days=1), last_final, freq="D") if d.dayofweek < 5]
        if not days:
            continue
        try:
            m15 = fetch(PAIRS[pair], "15m")
        except Exception as exc:
            print(f"[SKIP] {ASIA_NAME} {pair}: {exc}"); continue
        for d in days:
            if not (m15.index >= d + pd.Timedelta(hours=15, minutes=15)).any():
                break                                   # data for this day not published yet -> retry next run
            status, row = asia_day(pair, m15, d)
            if row:
                closed_rows.append(row)
            day_rows.append({"day": str(d.date()), "pair": pair, "status": status})
            st[pair] = str(d)
    if day_rows:
        pd.DataFrame(day_rows).to_csv(log_path, mode="a", header=not log_path.exists(), index=False)
    spath.write_text(json.dumps(st, indent=2))


# ------------------------------------------------------------------ reporting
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
    lines = ["# Project Salvation - FX paper trading", "",
             f"Start: {START_UTC:%Y-%m-%d} UTC | updated: {pd.Timestamp.now(tz='UTC'):%Y-%m-%d %H:%M} UTC",
             "All figures NET of costs (pips).", ""]
    if T.empty:
        lines.append("No closed trades yet.")
    else:
        present = [s for s in SLEEVE_ORDER if (T["sleeve"] == s).any()]
        rows = [{"sleeve": s, **metrics(T.loc[T["sleeve"] == s, "net_pips"])} for s in present]
        E = T[T["sleeve"].isin(list(ENSEMBLE))].copy()
        if len(E):
            E["w"] = E["net_pips"] * E["sleeve"].map(ENSEMBLE)
            rows.append({"sleeve": "BASELINE 50/50 (weighted)", **metrics(E["w"])})
        T2 = T.assign(net_2x=T["net_pips"] - T["cost_pips"])
        lines += ["## By sleeve", "", pd.DataFrame(rows).to_markdown(index=False), "",
                  "## Stress test: total net pips at 2x costs", "",
                  T2.groupby("sleeve")["net_2x"].sum().reindex(present).round(1).to_frame().to_markdown(), "",
                  "## Total net pips by pair", "",
                  T.pivot_table(index="pair", columns="sleeve", values="net_pips", aggfunc="sum")
                   .round(1).to_markdown(), "",
                  "## Exit reasons", "",
                  T.groupby(["sleeve", "exit_reason"]).size().unstack(fill_value=0).to_markdown(), "",
                  "## Net pips by month", "",
                  T.assign(month=pd.to_datetime(T["exit_time_utc"]).dt.strftime("%Y-%m"))
                   .pivot_table(index="month", columns="sleeve", values="net_pips", aggfunc="sum")
                   .round(1).to_markdown()]
    op = []
    for pair, ps in st.items():
        pip = _pip(pair)
        for sname, s in ps.get("sleeves", {}).items():
            p, last = s.get("pos"), ps.get("last_close")
            if p:
                op.append({"pair": pair, "sleeve": sname, "side": "LONG" if p["side"] == 1 else "SHORT",
                           "entry_time_utc": p["entry_time"], "entry": p["entry"], "bars_held": p["bars"],
                           "stop": p.get("stop"),
                           "unrealised_gross_pips": round((last - p["entry"]) * p["side"] / pip, 1) if last else None})
    pd.DataFrame(op, columns=["pair", "sleeve", "side", "entry_time_utc", "entry", "bars_held", "stop",
                              "unrealised_gross_pips"]).to_csv(OUT / "open_positions.csv", index=False)
    lines += ["", f"## Open 4h positions: {len(op)}",
              f"(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)"]
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")


# ------------------------------------------------------------------ main
def main(fetch=fetch_yahoo, now: pd.Timestamp | None = None) -> None:
    now = now or pd.Timestamp.now(tz="UTC")
    OUT.mkdir(parents=True, exist_ok=True)
    spath = OUT / "state.json"
    raw = json.loads(spath.read_text()) if spath.exists() else {}
    st = {k: _migrate(v) for k, v in raw.items()}
    closed: list = []
    for name, ticker in PAIRS.items():
        try:
            bars = to_h4(fetch(ticker, "1h"), now)
        except Exception as exc:
            print(f"[SKIP] {name}: {exc}"); continue
        if len(bars) < VOL_WIN + MOVE_BARS + TREND_LOOK // 2:
            print(f"[SKIP] {name}: only {len(bars)} completed 4h bars"); continue
        process_pair(name, bars, st.setdefault(name, {"sleeves": {}}), closed)
    process_asia(now, fetch, closed)
    if closed:
        tpath = OUT / "trades.csv"
        pd.DataFrame(closed).to_csv(tpath, mode="a", header=not tpath.exists(), index=False)
    spath.write_text(json.dumps(st, indent=2, default=float))
    write_reports(st)
    print(f"[OK] {now:%Y-%m-%d %H:%M} UTC | closed this run: {len(closed)}")


if __name__ == "__main__":
    main()
