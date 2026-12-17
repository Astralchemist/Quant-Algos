"""Frozen scoring for PREREGISTERED_forecast_vs_market.md.
    python3 -I compare.py --selftest   # parsing / coverage counts only, NO prices vs forecast, NO P&L
    python3 -I compare.py              # the single pre-registered run
"""
import json, glob, math, random, sys, collections, datetime as dt, statistics as st
from pathlib import Path
import numpy as np

H = Path("~/kalshi/forecast")  # [failed-edges] patched path
OFF = {"KXHIGHNY": 5, "KXHIGHMIA": 5, "KXHIGHLAX": 8, "KXHIGHCHI": 6, "KXHIGHTATL": 5, "KXHIGHTDAL": 6, "KXHIGHTBOS": 5, "KXHIGHAUS": 6}
STN = {"KXHIGHNY": "KNYC", "KXHIGHMIA": "KMIA", "KXHIGHLAX": "KLAX", "KXHIGHCHI": "KMDW", "KXHIGHTATL": "KATL",
       "KXHIGHTDAL": "KDFW", "KXHIGHTBOS": "KBOS", "KXHIGHAUS": "KAUS"}
SPLIT = dt.date(2026, 4, 1); START = dt.date(2025, 9, 1); END = dt.date(2026, 11, 7)
EDGE = 0.05; PMIN, PMAX = 0.03, 0.97; SEED = 20261108; NNULL = 200; NBOOT = 10000
fee = lambda p: 0.07 * p * (1 - p)
fee_r = lambda p: math.ceil(round(0.07 * p * (1 - p) * 100, 9)) / 100
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))


def edate(ev): return dt.datetime.strptime(ev.rsplit("-", 1)[1], "%y%b%d").date()


def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def q(c, side):  # candle close quote, live (*_dollars) or historical format
    v = c.get(side) or {}
    return num(v.get("close_dollars", v.get("close")))


# ---------- forecasts and actuals ----------
FC = {}   # (series, lead) -> {date: forecast high}
for s in OFF:
    h = json.load(open(H / "fcst" / f"{s}.json"))["hourly"]
    for lead in (1, 2):
        by = collections.defaultdict(list)
        for t, v in zip(h["time"], h[f"temperature_2m_previous_day{lead}"]):
            if v is not None: by[dt.date.fromisoformat(t[:10])].append(v)
        FC[(s, lead)] = {d: max(v) for d, v in by.items() if len(v) == 24}
CLI = collections.defaultdict(dict)
for s, sid in STN.items():
    for f in glob.glob(str(H / "cli" / f"{sid}_*.json")):
        for r in json.load(open(f)).get("results", []):
            if isinstance(r.get("high"), (int, float)): CLI[s][dt.date.fromisoformat(r["valid"])] = r["high"]


def calib(s, lead, D):
    fc = FC[(s, lead)]; cl = CLI[s]
    r = [cl[d] - fc[d] for d in (D - dt.timedelta(days=k) for k in range(3, 368)) if d in fc and d in cl]
    if len(r) < 60: return None
    return st.mean(r), max(st.pstdev(r), 1.0)


def bucket_p(b, mu, sd):
    lo, hi = b["lo"], b["hi"]   # integer bounds, inclusive; None = open
    up = 1.0 if hi is None else Phi((hi + 0.5 - mu) / sd)
    dn = 0.0 if lo is None else Phi((lo - 0.5 - mu) / sd)
    return max(up - dn, 0.0)


# ---------- Kalshi events ----------
def load_events():
    E = []; stats = collections.Counter()
    for f in sorted(glob.glob(str(H / "candles" / "*.json"))):
        ev = Path(f).stem; s = ev.split("-")[0]; D = edate(ev)
        if not (START <= D <= END) or s not in OFF: continue
        d = json.load(open(f)); stats["files"] += 1
        bs = []
        for m in d["markets"]:
            t = m.get("strike_type"); fl, cp = num(m.get("floor_strike")), num(m.get("cap_strike")); stats[f"strike:{t}"] += 1
            if t == "between": lo, hi = int(round(fl)), int(round(cp))
            elif t == "greater": lo, hi = int(math.floor(fl)) + 1, None
            elif t == "less": lo, hi = None, int(math.ceil(cp)) - 1
            else: continue
            bs.append(dict(tk=m["ticker"], lo=lo, hi=hi, win=m.get("result") == "yes", candles=d["candles"].get(m["ticker"], [])))
        if not bs or sum(b["win"] for b in bs) != 1:
            stats["no_single_winner"] += 1; continue
        E.append(dict(ev=ev, s=s, D=D, buckets=bs, hold=D >= SPLIT)); stats["events_ok"] += 1
    return E, stats


def quotes_at(b, ts):
    best = None
    for c in b["candles"]:
        e = c.get("end_period_ts")
        if e is not None and ts - 3 * 3600 < e <= ts and (best is None or e > best["end_period_ts"]): best = c
    if best is None: return None, None
    bid, ask = q(best, "yes_bid"), q(best, "yes_ask")
    return (bid if bid and bid > 0 else None), (ask if ask and ask > 0 and ask < 1 else None)


def decisions(E):
    """One record per (event, lead): forecast, calibration, market quotes. No P&L here."""
    R = []
    for e in E:
        s, D = e["s"], e["D"]
        for lead, day, hour in ((2, D - dt.timedelta(days=1), 12), (1, D, 8)):
            f = FC[(s, lead)].get(D); c = calib(s, lead, D)
            if f is None or c is None: continue
            ts = int(dt.datetime(day.year, day.month, day.day, hour, tzinfo=dt.timezone(dt.timedelta(hours=-OFF[s]))).timestamp())
            qs = [quotes_at(b, ts) for b in e["buckets"]]
            if all(a is None and b is None for a, b in qs): continue
            R.append(dict(e=e, lead=lead, f=f, m=c[0], sd=c[1], qs=qs))
    return R


def trades(R, fsub=None):
    out = []
    for i, r in enumerate(R):
        f = r["f"] if fsub is None else fsub[i]
        if f is None: continue
        mu = f + r["m"]
        for b, (bid, ask) in zip(r["e"]["buckets"], r["qs"]):
            p = bucket_p(b, mu, r["sd"])
            if ask is not None and PMIN <= ask <= PMAX and p - ask - fee(ask) >= EDGE:
                out.append((r["e"]["ev"], r["e"]["hold"], r["lead"], "yes", ask, (1.0 if b["win"] else 0.0) - ask - fee(ask), (1.0 if b["win"] else 0.0) - ask - fee_r(ask), r["e"]["s"]))
            if bid is not None and PMIN <= bid <= PMAX:
                na = 1 - bid
                if (1 - p) - na - fee(na) >= EDGE:
                    out.append((r["e"]["ev"], r["e"]["hold"], r["lead"], "no", na, (0.0 if b["win"] else 1.0) - na - fee(na), (0.0 if b["win"] else 1.0) - na - fee_r(na), r["e"]["s"]))
    return out


def boot(tr, k=5):
    g = collections.defaultdict(lambda: [0.0, 0])
    for t in tr: g[t[0]][0] += t[k]; g[t[0]][1] += 1
    s = np.array([v[0] for v in g.values()]); n = np.array([v[1] for v in g.values()])
    idx = np.random.default_rng(SEED).integers(0, len(s), (NBOOT, len(s)))
    b = s[idx].sum(1) / n[idx].sum(1)
    return np.percentile(b, 2.5), np.percentile(b, 97.5)


def logloss(R, hold):
    mod, mkt = [], []
    for r in R:
        if r["e"]["hold"] != hold or any(a is None or b is None for a, b in r["qs"]): continue
        mids = [(a + b) / 2 for a, b in r["qs"]]; tot = sum(mids)
        ps = [bucket_p(b, r["f"] + r["m"], r["sd"]) for b in r["e"]["buckets"]]; pt = sum(ps)
        w = [b["win"] for b in r["e"]["buckets"]].index(True)
        mod.append(-math.log(max(ps[w] / pt, 1e-6))); mkt.append(-math.log(max(mids[w] / tot, 1e-6)))
    return (st.mean(mod), st.mean(mkt), len(mod)) if mod else (float("nan"),) * 3


def main():
    E, stats = load_events()
    R = decisions(E)
    if "--selftest" in sys.argv:
        print("SELFTEST (counts only):", dict(stats))
        print(f"decisions with quotes: {len(R)} (T2 {sum(r['lead']==2 for r in R)}, T1 {sum(r['lead']==1 for r in R)}), "
              f"events {len({r['e']['ev'] for r in R})}, holdout share {np.mean([r['e']['hold'] for r in R]):.2f}")
        print("by city:", dict(collections.Counter(r["e"]["s"] for r in R)))
        print("calib sd sample:", [round(r["sd"], 2) for r in R[:8]])
        return
    T = trades(R)
    print(f"=== PRE-REGISTERED forecast_vs_market | {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M UTC}")
    print(f"events {len(E)}, decisions {len(R)}, trades {len(T)}\n")
    res = {}
    for name, hold in (("DISCOVERY", False), ("HOLDOUT", True)):
        t = [x for x in T if x[1] == hold]
        m = st.mean(x[5] for x in t) if t else float("nan")
        lo, hi = boot(t) if t else (float("nan"),) * 2
        res[name] = (len(t), m, lo, hi)
        print(f"{name:9} n={len(t):5d} mean P&L {m*100:+.2f}c/contract  95%[{lo*100:+.2f}, {hi*100:+.2f}]  "
              f"(fees rounded up: {st.mean(x[6] for x in t)*100 if t else float('nan'):+.2f}c)")
    # null
    rng = random.Random(SEED); nullm = []
    for _ in range(NNULL):
        fsub = []
        for r in R:
            fc = FC[(r["e"]["s"], r["lead"])]; D = r["e"]["D"]
            cands = [D + dt.timedelta(days=k) for k in range(-30, 31) if k != 0 and (D + dt.timedelta(days=k)) in fc]
            fsub.append(fc[rng.choice(cands)] if cands else None)
        tn = [x for x in trades(R, fsub) if x[1]]
        nullm.append(st.mean(x[5] for x in tn) if tn else 0.0)
    n95 = float(np.percentile(nullm, 95))
    print(f"NULL (shuffled-date forecast, {NNULL} draws) holdout mean P&L: median {np.median(nullm)*100:+.2f}c, 95th pct {n95*100:+.2f}c")
    n, m, lo, _ = res["HOLDOUT"]
    p1 = n >= 300 and m > 0 and lo > 0; p2 = res["DISCOVERY"][1] > 0; p3 = m > n95
    print(f"\nP1 holdout mean>0, CI lo>0, n>=300: {'PASS' if p1 else 'FAIL'}\nP2 discovery mean>0: {'PASS' if p2 else 'FAIL'}\n"
          f"P3 holdout > null 95th pct: {'PASS' if p3 else 'FAIL'}\nVERDICT: {'CONFIRMED' if p1 and p2 and p3 else 'REJECTED'}\n")
    print("---- reported, not judged ----")
    for hold in (False, True):
        a, b, k = logloss(R, hold)
        print(f"log loss ({'holdout' if hold else 'discovery'}, n={k}): model {a:.3f} vs market {b:.3f}  (lower is better)")
    for key, fn in (("lead", lambda x: f"T{x[2]}"), ("side", lambda x: x[3]), ("city", lambda x: x[7]),
                    ("price", lambda x: "<0.15" if x[4] < .15 else "0.15-0.50" if x[4] < .5 else "0.50-0.85" if x[4] < .85 else ">0.85")):
        g = collections.defaultdict(list)
        for x in T:
            if x[1]: g[fn(x)].append(x[5])
        print(f"holdout by {key}: " + "  ".join(f"{k}: n={len(v)} {st.mean(v)*100:+.2f}c" for k, v in sorted(g.items())))


if __name__ == "__main__":
    main()
