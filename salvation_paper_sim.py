# -*- coding: utf-8 -*-
"""
PROJECT SALVATION - FREE CLOUD PAPER TRADER v4 (GitHub Actions + Yahoo Finance)

NEW IN v4
  * FULL RUN LOG: every run records what it saw (data received per pair, prices, z-scores, trend, Asia range),
    what it did, and the verdict for every pair/sleeve/bar: NO_TRADE (+reason), SIGNAL, PAPER TRADE OPENED,
    HOLD, PAPER TRADE CLOSED (+pips). Files in paper_trading/logs/:
        run_log_YYYY-MM.txt   human-readable, appended every run (one block per run)
        decisions.csv         same events as a table (filter in Excel / pandas)
        last_run.txt          full log of the most recent run only
  * MORE FX: 21 cross pairs added (group EXTENDED). The original pairs stay group CORE and are reported
    separately so the original frozen test is not contaminated. EXTENDED costs are ASSUMPTIONS (not researched).
  * Yahoo is downloaded in one batch per interval (fewer requests, less rate limiting).

STRATEGIES (unchanged, frozen)
  4h (Yahoo 1h -> 4h UTC bars):
    REVERSAL   : z = 6-bar log move / (120-bar std of 4h log returns, shifted 1 bar, x sqrt(6)).
                 |z| >= 1.5 at bar close -> trade AGAINST the move at NEXT bar open, exit close of 3rd bar.
    TREND      : sign(close - close 90 bars ago) -> enter next bar open, exit close of 30th bar.
    BASELINE   : 50/50 REVERSAL + TREND.   REV_Z2: |z|>=2.0.   REV_SMART: + exit at 20-bar mean, stop 2xATR(14).
    REV_NOROLL : no signals at the 20:00-24:00 UTC bar close.
  15m (Yahoo 15m): ASIA_BREAKOUT_30_45: Asia range 00:00-07:00 UTC; 07:00 bar close outside range -> enter 07:15
    open; SL 30 pips, TP 45 pips, exit by 15:15 UTC; stop assumed first if both touched in one bar.
All rules use completed bars only (signal at bar close -> fill next bar open). Missed runs are replayed in order.
"""
import json, os
from pathlib import Path
import numpy as np
import pandas as pd

CORE_PAIRS = ["EURUSD", "GBPUSD", "AUDUSD", "NZDUSD", "USDJPY", "USDCHF", "USDCAD"]
EXT_PAIRS = ["EURGBP", "EURJPY", "GBPJPY", "AUDJPY", "EURCHF", "CADJPY", "CHFJPY", "NZDJPY", "EURAUD", "EURCAD",
             "EURNZD", "GBPCHF", "GBPAUD", "GBPCAD", "GBPNZD", "AUDNZD", "AUDCAD", "AUDCHF", "NZDCAD", "NZDCHF",
             "CADCHF"]
PAIRS = {p: f"{p}=X" for p in CORE_PAIRS + EXT_PAIRS}
COST = {  # round-trip pips. CORE = research values. EXTENDED = assumed typical retail spreads (not researched)
    "EURUSD": 0.8, "USDJPY": 0.9, "GBPUSD": 1.1, "AUDUSD": 1.1, "USDCHF": 1.3, "USDCAD": 1.3, "NZDUSD": 1.4,
    "EURGBP": 1.2, "EURJPY": 1.4, "GBPJPY": 2.2, "AUDJPY": 1.6, "EURCHF": 1.6, "CADJPY": 2.0, "CHFJPY": 2.4,
    "NZDJPY": 2.2, "EURAUD": 2.2, "EURCAD": 2.2, "EURNZD": 3.0, "GBPCHF": 2.6, "GBPAUD": 2.8, "GBPCAD": 2.8,
    "GBPNZD": 3.6, "AUDNZD": 2.2, "AUDCAD": 2.0, "AUDCHF": 2.0, "NZDCAD": 2.6, "NZDCHF": 2.6, "CADCHF": 2.4}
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
ASIA_CORE = ["EURUSD", "GBPUSD", "USDJPY"]
ASIA_PAIRS = list(PAIRS)                     # CORE 3 as researched + all others as EXTENDED
ASIA_COST = {"EURUSD": 1.0, "GBPUSD": 1.4, "USDJPY": 1.0}
ASIA_START_DAY = pd.Timestamp("2026-12-07", tz="UTC")
ASIA_SL, ASIA_TP, ASIA_MAX_BARS, ASIA_MIN_RANGE_BARS = 30.0, 45.0, 32, 24

SLEEVE_ORDER = list(SLEEVES) + [ASIA_NAME]
OUT = Path(os.environ.get("SALVATION_OUT", "paper_trading"))


def _pip(pair: str) -> float:
    return 0.01 if pair.endswith("JPY") else 0.0001


def group_of(pair: str, sleeve: str) -> str:
    core = ASIA_CORE if sleeve == ASIA_NAME else CORE_PAIRS
    return "CORE" if pair in core else "EXTENDED"


def _px(pair, x):
    return None if x is None or not np.isfinite(x) else round(float(x), 3 if pair.endswith("JPY") else 5)


# ------------------------------------------------------------------ run log
class RunLog:
    def __init__(self, now: pd.Timestamp):
        self.now, self.lines, self.events = now, [], []

    def note(self, text: str) -> None:
        self.lines.append(text)

    def ev(self, pair, sleeve, bar, verdict, detail) -> None:
        bar_s = "" if bar is None else str(pd.Timestamp(bar).strftime("%Y-%m-%d %H:%M"))
        self.events.append({"run_utc": self.now.strftime("%Y-%m-%d %H:%M"), "pair": pair, "sleeve": sleeve,
                            "group": group_of(pair, sleeve) if pair else "", "bar_end_utc": bar_s,
                            "verdict": verdict, "detail": detail})
        self.lines.append(f"  {bar_s:16} {pair:7} {sleeve:20} {verdict:22} {detail}")

    def save(self) -> None:
        d = OUT / "logs"
        d.mkdir(parents=True, exist_ok=True)
        counts = pd.Series([e["verdict"] for e in self.events]).value_counts().to_dict() if self.events else {}
        head = [f"===== RUN {self.now:%Y-%m-%d %H:%M} UTC =====",
                "Verdict counts: " + (", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "no events")]
        block = "\n".join(head + self.lines) + "\n\n"
        with (d / f"run_log_{self.now:%Y-%m}.txt").open("a", encoding="utf-8") as f:
            f.write(block)
        (d / "last_run.txt").write_text(block, encoding="utf-8")
        if self.events:
            p = d / "decisions.csv"
            pd.DataFrame(self.events).to_csv(p, mode="a", header=not p.exists(), index=False)


# ------------------------------------------------------------------ data
def _clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns=str.lower)[["open", "high", "low", "close"]].astype(float).dropna()
    df.index = df.index.tz_localize("UTC") if df.index.tz is None else df.index.tz_convert("UTC")
    return df[~df.index.duplicated(keep="last")].sort_index()


def fetch_all(tickers: list, interval: str) -> dict:
    """One batched Yahoo request; per-ticker retry for anything missing. Returns {ticker: df or error str}."""
    import yfinance as yf
    period = "180d" if interval == "1h" else "59d"
    out = {}
    try:
        raw = yf.download(tickers, period=period, interval=interval, group_by="ticker", progress=False,
                          auto_adjust=False, threads=True)
        for t in tickers:
            try:
                df = _clean(raw[t]) if isinstance(raw.columns, pd.MultiIndex) else _clean(raw)
                if not df.empty:
                    out[t] = df
            except Exception:
                pass
    except Exception:
        pass
    for t in tickers:
        if t in out:
            continue
        try:
            df = yf.download(t, period=period, interval=interval, progress=False, auto_adjust=False, threads=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = _clean(df)
            out[t] = df if not df.empty else f"no {interval} data"
        except Exception as exc:
            out[t] = f"{type(exc).__name__}: {exc}"
    return out


def to_h4(h1: pd.DataFrame, now: pd.Timestamp) -> pd.DataFrame:
    g = h1.resample("4h", origin="epoch", label="left", closed="left")
    b = pd.DataFrame({"open": g["open"].first(), "high": g["high"].max(),
                      "low": g["low"].min(), "close": g["close"].last()}).dropna()
    b["end"] = b.index + pd.Timedelta(hours=4)
    return b[b["end"] <= now]


def is_weekend(end: pd.Timestamp) -> bool:
    return (end.dayofweek == 4 and end.hour >= 20) or end.dayofweek >= 5


# ------------------------------------------------------------------ 4h sleeves
def _migrate(ps: dict) -> dict:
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


def process_pair(name: str, bars: pd.DataFrame, ps: dict, closed_rows: list, log: RunLog) -> int:
    pip = _pip(name)
    c, h, l, o = bars["close"], bars["high"], bars["low"], bars["open"]
    lr = np.log(c).diff()
    vol = lr.rolling(VOL_WIN, min_periods=VOL_WIN).std().shift(1) * np.sqrt(MOVE_BARS)
    z = ((np.log(c) - np.log(c.shift(MOVE_BARS))) / vol).to_numpy(float)
    ref = c.shift(TREND_LOOK).to_numpy(float)
    trend = np.sign(c.to_numpy(float) - ref)
    tr = pd.concat([h - l, (h - c.shift(1)).abs(), (l - c.shift(1)).abs()], axis=1).max(axis=1)
    atr = tr.rolling(ATR_WIN, min_periods=ATR_WIN).mean().to_numpy(float)
    sma = {n: c.rolling(n, min_periods=n).mean().to_numpy(float)
           for n in {s.get("mean_exit") for s in SLEEVES.values() if s.get("mean_exit")}}
    O, H, L, C = o.to_numpy(float), h.to_numpy(float), l.to_numpy(float), c.to_numpy(float)
    ends = bars["end"]
    new_bars = 0
    for sname, cfg in SLEEVES.items():
        st = ps["sleeves"].setdefault(sname, {"last_end": None, "pos": None, "pending": None})
        last = pd.Timestamp(st["last_end"]) if st["last_end"] else START_UTC
        for i in np.flatnonzero(((ends > last) & (bars.index >= START_UTC)).to_numpy()):
            new_bars += 1
            t0, end = bars.index[i], ends.iloc[i]
            seen = (f"O={_px(name, O[i])} H={_px(name, H[i])} L={_px(name, L[i])} C={_px(name, C[i])}")
            if st["pending"] is not None:
                side, a = st["pending"]["side"], st["pending"]["atr"]
                stop = O[i] - side * cfg["stop_atr"] * a if cfg.get("stop_atr") and a else None
                st["pos"] = {"side": side, "entry": O[i], "entry_time": str(t0), "bars": 0, "stop": stop}
                st["pending"] = None
                log.ev(name, sname, t0, "PAPER_TRADE_OPENED",
                       f"{'LONG' if side == 1 else 'SHORT'} at bar open {_px(name, O[i])}"
                       + (f", stop {_px(name, stop)}" if stop is not None else ""))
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
                    net = gross - COST[name]
                    closed_rows.append({"pair": name, "sleeve": sname, "side": "LONG" if side == 1 else "SHORT",
                                        "entry_time_utc": p["entry_time"], "exit_time_utc": str(end),
                                        "entry": p["entry"], "exit": float(px), "bars_held": p["bars"],
                                        "gross_pips": round(gross, 2), "cost_pips": COST[name],
                                        "net_pips": round(net, 2), "exit_reason": reason})
                    log.ev(name, sname, end, "PAPER_TRADE_CLOSED",
                           f"{reason} at {_px(name, px)} after {p['bars']} bars | gross {gross:+.1f} | "
                           f"cost {COST[name]} | NET {net:+.1f} pips | saw {seen}")
                    st["pos"], closed_now = None, True
                else:
                    unreal = (C[i] - p["entry"]) * side / pip
                    log.ev(name, sname, end, "HOLD",
                           f"{'LONG' if side == 1 else 'SHORT'} bar {p['bars']}/{cfg['hold']} | "
                           f"unrealised {unreal:+.1f} pips gross | saw {seen}")
            if st["pos"] is None and not closed_now:
                if is_weekend(end):
                    log.ev(name, sname, end, "NO_TRADE", f"weekend window (no new entries) | saw {seen}")
                elif cfg["kind"] == "rev":
                    zt = cfg["z"]
                    if not np.isfinite(z[i]):
                        log.ev(name, sname, end, "NO_TRADE", "z not available (insufficient history)")
                    elif end.hour in cfg.get("skip_fill_hours", []) and abs(z[i]) >= zt:
                        log.ev(name, sname, end, "NO_TRADE", f"z={z[i]:+.2f} would signal but rollover bar is skipped")
                    elif abs(z[i]) >= zt:
                        side = -1 if z[i] > 0 else 1
                        st["pending"] = {"side": side, "atr": float(atr[i]) if np.isfinite(atr[i]) else None}
                        log.ev(name, sname, end, "SIGNAL",
                               f"z={z[i]:+.2f} beyond +/-{zt} -> fade: {'LONG' if side == 1 else 'SHORT'} "
                               f"at next bar open | saw {seen}")
                    else:
                        log.ev(name, sname, end, "NO_TRADE", f"z={z[i]:+.2f} inside +/-{zt} | saw {seen}")
                else:
                    if not np.isfinite(trend[i]) or trend[i] == 0:
                        log.ev(name, sname, end, "NO_TRADE", "trend not available / flat")
                    else:
                        side = int(trend[i])
                        st["pending"] = {"side": side, "atr": float(atr[i]) if np.isfinite(atr[i]) else None}
                        log.ev(name, sname, end, "SIGNAL",
                               f"close {_px(name, C[i])} vs 90 bars ago {_px(name, ref[i])} -> "
                               f"{'LONG' if side == 1 else 'SHORT'} at next bar open")
            elif closed_now and not is_weekend(end):
                log.ev(name, sname, end, "NO_TRADE", "just exited this bar; may re-enter from next bar")
            st["last_end"] = str(end)
    ps["last_close"] = float(C[-1]) if len(C) else None
    return new_bars


# ------------------------------------------------------------------ Asia breakout (15m)
def asia_day(pair: str, m15: pd.DataFrame, day: pd.Timestamp):
    """Returns (status, trade_row_or_None, what_it_saw_text). Uses only bars of that day."""
    pip = _pip(pair)
    cost = ASIA_COST.get(pair, COST[pair])
    asia = m15[(m15.index >= day) & (m15.index < day + pd.Timedelta(hours=7))]
    t_sig, t_ent = day + pd.Timedelta(hours=7), day + pd.Timedelta(hours=7, minutes=15)
    if len(asia) < ASIA_MIN_RANGE_BARS or t_sig not in m15.index or t_ent not in m15.index:
        return "SKIP_DATA", None, (f"asia bars={len(asia)}/28, 07:00 bar={'yes' if t_sig in m15.index else 'no'}, "
                                   f"07:15 bar={'yes' if t_ent in m15.index else 'no'}")
    hi, lo = asia["high"].max(), asia["low"].min()
    sig_close = m15.at[t_sig, "close"]
    seen = (f"asia high {_px(pair, hi)} low {_px(pair, lo)} (range {(hi - lo) / pip:.1f} pips), "
            f"07:00 bar close {_px(pair, sig_close)}")
    side = 1 if sig_close > hi else (-1 if sig_close < lo else 0)
    if side == 0:
        return "NO_SIGNAL", None, seen + " -> inside range"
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
    seen += (f" -> {'BUY' if side == 1 else 'SELL'} at 07:15 open {_px(pair, entry)}, SL {_px(pair, stop)}, "
             f"TP {_px(pair, target)} | exit {reason} at {_px(pair, px)} after {held} bars | gross {gross:+.1f} | "
             f"cost {cost} | NET {gross - cost:+.1f} pips")
    return "TRADE", {"pair": pair, "sleeve": ASIA_NAME, "side": "LONG" if side == 1 else "SHORT",
                     "entry_time_utc": str(t_ent), "exit_time_utc": str(exit_t), "entry": entry, "exit": float(px),
                     "bars_held": held, "gross_pips": round(gross, 2), "cost_pips": cost,
                     "net_pips": round(gross - cost, 2), "exit_reason": reason}, seen


def process_asia(now, fetch, closed_rows, log: RunLog) -> None:
    spath = OUT / "asia_state.json"
    st = json.loads(spath.read_text()) if spath.exists() else {}
    last_final = (now - pd.Timedelta(hours=15, minutes=15)).floor("D")
    todo = {}
    for pair in ASIA_PAIRS:
        done = pd.Timestamp(st[pair]) if pair in st else ASIA_START_DAY - pd.Timedelta(days=1)
        days = [d for d in pd.date_range(done + pd.Timedelta(days=1), last_final, freq="D") if d.dayofweek < 5]
        if days:
            todo[pair] = days
    if not todo:
        log.note(f"[ASIA] nothing to evaluate: today's session is final after 15:15 UTC "
                 f"(last final day {last_final.date()})")
        return
    data = fetch([PAIRS[p] for p in todo], "15m")
    for pair, days in todo.items():
        m15 = data.get(PAIRS[pair])
        if not isinstance(m15, pd.DataFrame):
            log.ev(pair, ASIA_NAME, None, "DATA_ERROR", f"15m download failed: {m15}; will retry next run")
            continue
        for d in days:
            if not (m15.index >= d + pd.Timedelta(hours=15)).any():
                log.ev(pair, ASIA_NAME, d, "WAITING", "15m data for this day not published yet; retry next run")
                break
            status, row, seen = asia_day(pair, m15, d)
            if row:
                closed_rows.append(row)
                log.ev(pair, ASIA_NAME, d, "PAPER_TRADE_CLOSED", seen)
            else:
                log.ev(pair, ASIA_NAME, d, "NO_TRADE", f"{status}: {seen}")
            st[pair] = str(d)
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
             "All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.",
             "Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv", ""]
    if T.empty:
        lines.append("No closed trades yet.")
    else:
        T["group"] = [group_of(p, s) for p, s in zip(T["pair"], T["sleeve"])]
        for grp in ("CORE", "EXTENDED"):
            G = T[T["group"] == grp]
            if G.empty:
                continue
            present = [s for s in SLEEVE_ORDER if (G["sleeve"] == s).any()]
            rows = [{"sleeve": s, **metrics(G.loc[G["sleeve"] == s, "net_pips"])} for s in present]
            E = G[G["sleeve"].isin(list(ENSEMBLE))].copy()
            if len(E):
                E["w"] = E["net_pips"] * E["sleeve"].map(ENSEMBLE)
                rows.append({"sleeve": "BASELINE 50/50 (weighted)", **metrics(E["w"])})
            lines += [f"## {grp} - by sleeve", "", pd.DataFrame(rows).to_markdown(index=False), "",
                      f"## {grp} - total net pips at 2x costs", "",
                      G.assign(n2=G["net_pips"] - G["cost_pips"]).groupby("sleeve")["n2"].sum()
                       .reindex(present).round(1).to_frame("net_2x").to_markdown(), ""]
        lines += ["## Total net pips by pair", "",
                  T.pivot_table(index="pair", columns="sleeve", values="net_pips", aggfunc="sum")
                   .round(1).to_markdown(), "",
                  "## Exit reasons", "",
                  T.groupby(["sleeve", "exit_reason"]).size().unstack(fill_value=0).to_markdown(), "",
                  "## Net pips by month (CORE)", "",
                  T[T["group"] == "CORE"].assign(month=pd.to_datetime(T["exit_time_utc"]).dt.strftime("%Y-%m"))
                   .pivot_table(index="month", columns="sleeve", values="net_pips", aggfunc="sum")
                   .round(1).to_markdown()]
    op = []
    for pair, ps in st.items():
        pip = _pip(pair)
        for sname, s in ps.get("sleeves", {}).items():
            p, last = s.get("pos"), ps.get("last_close")
            if p:
                op.append({"pair": pair, "group": group_of(pair, sname), "sleeve": sname,
                           "side": "LONG" if p["side"] == 1 else "SHORT", "entry_time_utc": p["entry_time"],
                           "entry": p["entry"], "bars_held": p["bars"], "stop": p.get("stop"),
                           "unrealised_gross_pips": round((last - p["entry"]) * p["side"] / pip, 1) if last else None})
    pd.DataFrame(op, columns=["pair", "group", "sleeve", "side", "entry_time_utc", "entry", "bars_held", "stop",
                              "unrealised_gross_pips"]).to_csv(OUT / "open_positions.csv", index=False)
    lines += ["", f"## Open 4h positions: {len(op)}",
              "(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)"]
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")


# ------------------------------------------------------------------ main
def main(fetch=fetch_all, now: pd.Timestamp | None = None) -> None:
    now = now or pd.Timestamp.now(tz="UTC")
    OUT.mkdir(parents=True, exist_ok=True)
    log = RunLog(now)
    spath = OUT / "state.json"
    raw = json.loads(spath.read_text()) if spath.exists() else {}
    st = {k: _migrate(v) for k, v in raw.items()}
    closed: list = []
    log.note(f"[DATA] requesting 1h Yahoo data for {len(PAIRS)} pairs ...")
    data = fetch(list(PAIRS.values()), "1h")
    for name, ticker in PAIRS.items():
        h1 = data.get(ticker)
        if not isinstance(h1, pd.DataFrame):
            log.ev(name, "DATA", None, "DATA_ERROR", f"1h download failed: {h1}; will catch up next run")
            continue
        bars = to_h4(h1, now)
        if len(bars) < VOL_WIN + MOVE_BARS + TREND_LOOK // 2:
            log.ev(name, "DATA", None, "DATA_ERROR", f"only {len(bars)} completed 4h bars (need history)")
            continue
        log.note(f"[DATA] {name:7} 1h rows={len(h1)} last 1h={h1.index[-1]:%Y-%m-%d %H:%M} | completed 4h bars="
                 f"{len(bars)} last 4h close={bars['end'].iloc[-1]:%Y-%m-%d %H:%M} C={_px(name, bars['close'].iloc[-1])}")
        n = process_pair(name, bars, st.setdefault(name, {"sleeves": {}}), closed, log)
        if n == 0:
            log.note(f"         {name:7} no new completed 4h bar since last run -> nothing to decide")
    process_asia(now, fetch, closed, log)
    if closed:
        tpath = OUT / "trades.csv"
        pd.DataFrame(closed).to_csv(tpath, mode="a", header=not tpath.exists(), index=False)
    spath.write_text(json.dumps(st, indent=2, default=float))
    write_reports(st)
    log.note(f"[RESULT] paper trades closed this run: {len(closed)}")
    log.save()
    print(f"[OK] {now:%Y-%m-%d %H:%M} UTC | closed this run: {len(closed)} | events logged: {len(log.events)}")


if __name__ == "__main__":
    main()
