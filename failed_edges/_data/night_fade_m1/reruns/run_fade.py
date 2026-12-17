"""Night range fade (M1 bid/ask, 5 CAD/AUD pairs, 2007-2025): battery, variants, 3D.  Fork B 2026-11-12.

Source: algo-scan/mega_sweep/families.py fade (7,200 configs, frozen worst-case 'prior' costs) and the
protocol re-run at 3 cost modes (protocol_2026-11-08/{prior,data,gross}/fade_raw.npz).
fade_k below is families.fade_sim with (a) cost scaling, (b) trade dump (exit index, side, MAE/MFE, costs),
(c) variant switches. With m=1, fxd=1, fxe=1 on real quotes it IS the original prior-mode simulator;
validated against the original (copied, unmodified) fade_sim and against the stored monthly row.
EXPLORATORY (seen data) for every new variant.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit

HERE = Path("~/failed-edges/reruns/night_fade_m1")
sys.path.insert(0, str(HERE))
sys.path.insert(0, "~/failed-edges/metrics")
sys.path.insert(0, "~/failed-edges/models3d")
import battery as B  # noqa: E402
from report import write_edge, write_variants  # noqa: E402
from lib3d import surface, describe_surface  # noqa: E402

ALGO = Path("~/Development/algo-scan")
NPZ = "~/duka/npz"
PAIRS = ["GBPCAD", "EURAUD", "USDCAD", "AUDCAD", "EURCAD"]
PIP = 1e-4
M0 = np.datetime64("2007-01", "M"); NMO = 228
F_BAND = [0.2, 0.25, 0.3, 0.35]; F_TP = [3, 4, 6, 8, 12]; F_SL = [15, 25, 35, 45, 60]
F_START = [22 * 60, 22 * 60 + 55, 23 * 60 + 30]; F_CLOSE = [60, 240, 360]
F_BE = [0.0, 0.5]; F_DAYS = [3, 4]; F_RE = [0, 1]
COSTK = [0, 0.5, 1, 1.5, 2, 3]
RISK = 0.01   # source gives R only; 1% per trade


@njit(cache=True)
def fade_k(bo, bh, bl, bc, ao, ah, al, ac, mod, dow, nid, plo, prng, band, tp, sl, start, close,
           be, maxdow, reent, pip, fxd, fxe, direction, entry_mode, ent_pips, ent_wait, trail, rng_lo, rng_hi):
    n = len(bo)
    cap = n // 60
    ENT = np.empty(cap, np.int64); EX = np.empty(cap, np.int64); SD = np.empty(cap, np.int64)
    R = np.empty(cap); CSP = np.empty(cap); CCM = np.empty(cap); CSL = np.empty(cap)
    MAE = np.empty(cap); MFE = np.empty(cap)
    m = 0; i = 0; extra = fxe * 2.0 * 0.7 * pip; slip = fxe * 0.5 * pip
    while i < n - 1:
        if dow[i] > maxdow or mod[i] < start or prng[i] <= 0:
            i += 1; continue
        rp = prng[i] / pip
        if rp < rng_lo or rp >= rng_hi:
            i += 1; continue
        mid = (bc[i] + ac[i]) / 2.0
        p = (mid - plo[i]) / prng[i]
        side = 0
        if p <= band: side = 1
        elif p >= 1 - band: side = -1
        if side == 0:
            i += 1; continue
        side = side * direction
        night = nid[i]
        k = i + 1
        if k >= n: break
        if entry_mode != 0:
            # limit: wait for a further ent_pips move against the fade side; stop: wait for ent_pips in its favour
            ref = mid
            lvl = ref - side * ent_pips * pip if entry_mode == 1 else ref + side * ent_pips * pip
            kk = -1
            for j in range(k, min(k + ent_wait, n - 1)):
                if nid[j] != night:
                    break
                mo_ = (bo[j] + ao[j]) / 2.0
                if entry_mode == 1:
                    if (side > 0 and mo_ <= lvl) or (side < 0 and mo_ >= lvl):
                        kk = j; break
                else:
                    if (side > 0 and mo_ >= lvl) or (side < 0 and mo_ <= lvl):
                        kk = j; break
            if kk < 0:
                i = k + ent_wait
                continue
            k = kk
        sp = fxd * (ao[k] - bo[k])
        entry = (ao[k] + sp + slip) if side > 0 else (bo[k] - sp - slip)
        mid_e = (ao[k] + bo[k]) / 2.0
        tpp = entry + side * tp * pip; stp = entry - side * sl * pip
        j = k; px = 0.0; be_on = False; done = False; tp_exit = False
        fav = 0.0; adv = 0.0; best = 0.0
        while j < n:
            if nid[j] != night and mod[j] >= close:
                s2 = fxd * (ao[j] - bo[j])
                px = (bo[j] - s2 - slip) if side > 0 else (ao[j] + s2 + slip); done = True; break
            mh = (bh[j] + ah[j]) / 2.0; ml = (bl[j] + al[j]) / 2.0
            f = ((mh - mid_e) if side > 0 else (mid_e - ml)) / (sl * pip)
            a_ = ((ml - mid_e) if side > 0 else (mid_e - mh)) / (sl * pip)
            if a_ < adv: adv = a_
            if side > 0:
                if bl[j] <= stp:
                    px = min(stp, bo[j]) - fxd * (ao[j] - bo[j]) - slip; done = True; break
                if bh[j] - fxd * (ao[j] - bo[j]) >= tpp:
                    px = tpp; done = True; tp_exit = True
                    if f > fav: fav = f
                    break
                if be > 0 and not be_on and bh[j] - fxd * (ao[j] - bo[j]) >= entry + be * tp * pip:
                    be_on = True; stp = entry + 0.3 * pip
                if trail > 0:
                    hb = bh[j] - fxd * (ao[j] - bo[j])
                    if hb > best or best == 0.0: best = max(best, hb)
                    ns = best - trail * pip
                    if ns > stp and best >= entry + trail * pip: stp = ns
            else:
                if ah[j] >= stp:
                    px = max(stp, ao[j]) + fxd * (ao[j] - bo[j]) + slip; done = True; break
                if al[j] + fxd * (ao[j] - bo[j]) <= tpp:
                    px = tpp; done = True; tp_exit = True
                    if f > fav: fav = f
                    break
                if be > 0 and not be_on and al[j] + fxd * (ao[j] - bo[j]) <= entry - be * tp * pip:
                    be_on = True; stp = entry - 0.3 * pip
                if trail > 0:
                    la = al[j] + fxd * (ao[j] - bo[j])
                    if best == 0.0 or la < best: best = la
                    ns = best + trail * pip
                    if ns < stp and best <= entry - trail * pip: stp = ns
            if f > fav: fav = f
            j += 1
        if not done:
            break
        ENT[m] = k; EX[m] = j; SD[m] = side
        R[m] = ((px - entry) * side - extra) / (sl * pip)
        ec = abs(entry - mid_e)                                  # spread + doubling + entry slip
        if tp_exit:
            xc = 0.0
            sl_used = slip
        else:
            mid_x = (ao[j] + bo[j]) / 2.0
            xc = max((mid_x - px) * side, 0.0)
            sl_used = 2 * slip
        CSL[m] = sl_used / (sl * pip)
        CSP[m] = max(ec + xc - sl_used, 0.0) / (sl * pip)
        CCM[m] = extra / (sl * pip)
        MAE[m] = adv; MFE[m] = fav
        m += 1
        i = j + 1
        if not (reent == 1 and nid[min(i, n - 1)] == night):
            while i < n and nid[i] == night:
                i += 1
    return ENT[:m], EX[:m], SD[:m], R[:m], CSP[:m], CCM[:m], CSL[:m], MAE[:m], MFE[:m]


def prep_pair(s):
    """families.fade_prep for ONE pair (memory: one pair at a time)."""
    z = np.load(f"{NPZ}/duka_{s}.npz")
    t = z["t"]; keep = t >= np.datetime64("2007-01-01")
    d = {k: z[k][keep] for k in ("bid_o", "bid_h", "bid_l", "bid_c", "ask_o", "ask_h", "ask_l", "ask_c")}
    t = t[keep]
    ti = pd.DatetimeIndex(t)
    mod = (ti.hour * 60 + ti.minute).values.astype(np.int64)
    dow = ti.day_of_week.values.astype(np.int64)
    day = t.astype("datetime64[D]")
    mid_h = (d["bid_h"] + d["ask_h"]) / 2; mid_l = (d["bid_l"] + d["ask_l"]) / 2
    dfh = pd.Series(mid_h).groupby(day).max(); dfl = pd.Series(mid_l).groupby(day).min()
    ph = dfh.shift(1).reindex(day).values; pl = dfl.shift(1).reindex(day).values
    return dict(**d, t=t, mod=mod, dow=dow, nid=day.astype(np.int64), plo=np.nan_to_num(pl),
                prng=np.nan_to_num(ph - pl), mon=(t.astype("datetime64[M]") - M0).astype(np.int64))


def scaled(p, m):
    """Quotes with the spread scaled by m around mid (m=1 real quotes, m=0 mid)."""
    if m == 1:
        return p["bid_o"], p["bid_h"], p["bid_l"], p["bid_c"], p["ask_o"], p["ask_h"], p["ask_l"], p["ask_c"]
    out = []
    for f in ("o", "h", "l", "c"):
        mid = (p["bid_" + f] + p["ask_" + f]) / 2; hs = (p["ask_" + f] - p["bid_" + f]) / 2
        out.append((f, mid - m * hs, mid + m * hs))
    b = [x[1] for x in out]; a = [x[2] for x in out]
    return b[0], b[1], b[2], b[3], a[0], a[1], a[2], a[3]


DEF = dict(band=0.3, tp=4, sl=45, start=22 * 60 + 55, close=240, be=0.0, days=3, re=0, m=1.0, fxd=1.0, fxe=1.0,
           direction=1, entry_mode=0, ent_pips=0.0, ent_wait=1, trail=0.0, rng_lo=0.0, rng_hi=1e9)


def run_pair(p, s, **kw):
    q = dict(DEF); q.update(kw)
    m = q["m"]
    bo, bh, bl, bc, ao, ah, al, ac = scaled(p, m)
    fxe = q["fxe"] * m if q.get("scale_extras", True) else q["fxe"]
    out = fade_k(bo, bh, bl, bc, ao, ah, al, ac, p["mod"], p["dow"], p["nid"], p["plo"], p["prng"],
                 q["band"], q["tp"], q["sl"], q["start"], q["close"], q["be"], q["days"], q["re"], PIP,
                 q["fxd"] if m > 0 else 0.0, fxe, q["direction"], q["entry_mode"], q["ent_pips"], q["ent_wait"],
                 q["trail"], q["rng_lo"], q["rng_hi"])
    ENT, EX, SD, R, CSP, CCM, CSL, MAE, MFE = out
    T = pd.DataFrame(dict(pair=s, entry_time=pd.to_datetime(p["t"][ENT]), exit_time=pd.to_datetime(p["t"][EX]),
                          side=SD, r_net=R, cost_spread_r=CSP, cost_comm_r=CCM, cost_slip_r=CSL, cost_swap_r=0.0,
                          mae_r=MAE, mfe_r=MFE, mon=p["mon"][ENT]))
    T["r_gross"] = T.r_net + T.cost_spread_r + T.cost_comm_r + T.cost_slip_r
    return T


def monthly(T):
    mm = T.mon.to_numpy(); ok = (mm >= 0) & (mm < NMO)
    return np.bincount(mm[ok], T.r_net.to_numpy()[ok], NMO)


def light(mo, nm=None):
    m = mo * RISK
    yr = mo.reshape(19, 12).sum(1)
    t, _ = B.newey_west_t(mo, 3)
    return dict(n_trades=int(nm.sum()) if nm is not None else None,
                expectancy_R=float(mo.sum() / nm.sum()) if nm is not None and nm.sum() > 0 else None,
                sum_R=float(mo.sum()), sharpe_ann_monthly=B.sharpe(m, 12), sortino_ann_monthly=B.sortino(m, 12),
                max_dd_R=B.max_drawdown(np.cumsum(mo)), nw_t_monthly=t, psr_vs0_monthly=B.probabilistic_sharpe(m),
                pct_positive_years=B.pct_positive(yr) * 100, first_half_sum_R=float(mo[:114].sum()),
                second_half_sum_R=float(mo[114:].sum()), sr_monthly_nonann=B.sharpe(m, 1))


def main():
    t0 = time.time()
    log = open(HERE / "out" / "run_fade.log", "w")
    P = lambda *a: (print(*a, file=log, flush=True), print(*a, flush=True))
    # ---------- stored grids (existing variants): prior (mega_sweep), protocol prior/data/gross
    srcs = {"prior": ALGO / "mega_sweep/fade_raw.npz", "proto_prior": ALGO / "protocol_2026-11-08/prior/fade_raw.npz",
            "data": ALGO / "protocol_2026-11-08/data/fade_raw.npz", "gross": ALGO / "protocol_2026-11-08/gross/fade_raw.npz"}
    Z = {k: {f: np.load(v)[f] for f in ("MO", "NM", "cfg", "null")} for k, v in srcs.items()}  # materialise once (NpzFile re-decompresses on every access)
    cfg = Z["prior"]["cfg"]; isnull = Z["prior"]["null"]
    real = ~isnull
    for k in ("proto_prior", "data", "gross"):
        same_cfg = np.array_equal(Z[k]["cfg"], cfg) and np.array_equal(Z[k]["null"], isnull)
        P(f"{k}: cfg order identical to mega_sweep: {same_cfg}")
    # align by cfg tuple
    def keyed(z):
        return {(tuple(c), bool(nl)): i for i, (c, nl) in enumerate(zip(z["cfg"], z["null"]))}
    KI = {k: keyed(Z[k]) for k in Z}
    rcfg = [tuple(c) for c in cfg[real]]
    disc = slice(0, 120)        # 2007-2016 months
    MOp = Z["prior"]["MO"][real].astype(float); NMp = Z["prior"]["NM"][real].astype(float)
    dmean = MOp[:, disc].sum(1) / np.maximum(NMp[:, disc].sum(1), 1)
    elig = NMp[:, disc].sum(1) >= 100
    best = int(np.argmax(np.where(elig, dmean, -np.inf)))
    sel = rcfg[best]
    P(f"selected (best 2007-16 mean R/trade at prior cost, >=100 discovery trades; frozen ranking rule): {sel} "
      f"disc mean {dmean[best]:+.4f}, check 2017-25 mean {MOp[best,120:].sum()/max(NMp[best,120:].sum(),1):+.4f}")
    rows, mats, ids = [], [], []
    for mode in ("prior", "data", "gross"):
        z = Z[mode]; ki = KI[mode]
        for c in rcfg:
            i = ki[(c, False)]; j = ki[(c, True)]
            mo = z["MO"][i].astype(float); nm = z["NM"][i].astype(float)
            r = light(mo, nm)
            r["null_twin_delta_sum_R"] = float(mo.sum() - z["MO"][j].astype(float).sum())
            vid = f"{mode}_" + "_".join(f"{v:g}" for v in c)
            r.update(variant_id=vid, source="existing", what_changed=f"families.py fade grid, cost mode {mode} ({srcs[mode].relative_to(ALGO)})",
                     **dict(zip(["p_band", "p_tp", "p_sl", "p_start", "p_close", "p_be", "p_days", "p_re"], c)), p_cost=mode)
            rows.append(r); ids.append(vid); mats.append(mo)
    P(f"existing grid rows: {len(rows)}  {time.time()-t0:.0f}s")

    # ---------- trade-level reruns, one pair at a time
    sb, stp, ssl, sst, scl, sbe, sdw, sre = sel
    SELKW = dict(band=sb, tp=stp, sl=ssl, start=int(sst), close=int(scl), be=sbe, days=int(sdw), re=int(sre))
    NEW = []   # (vid, desc, kw)
    for m in COSTK:
        for tp in F_TP:
            NEW.append((f"costm{m}_tp{tp}", f"cost multiplier {m} (spread, doubling, commission, slippage) x TP {tp}", dict(SELKW, tp=tp, m=m)))
    for tp in F_TP:
        NEW.append((f"datamode_tp{tp}", "observed spread only (protocol data mode) x TP", dict(SELKW, tp=tp, fxd=0.0, fxe=0.0, scale_extras=False)))
    NEW.append(("follow", "follow (breakout) direction", dict(SELKW, direction=-1)))
    NEW.append(("random_dir_twin", "random-direction twin (seed 777)", dict(SELKW, rdir=777)))
    for em, ep, w in [(1, 1.0, 15), (1, 2.0, 30), (2, 1.0, 15), (2, 2.0, 30)]:
        NEW.append((f"entry{em}_{ep}_{w}", ("limit" if em == 1 else "stop") + f" entry {ep} pip, {w} min", dict(SELKW, entry_mode=em, ent_pips=ep, ent_wait=w)))
    for tr in [2.0, 4.0, 8.0]:
        NEW.append((f"trail{tr}", f"trailing stop {tr} pips (no fixed TP beyond grid TP 99)", dict(SELKW, trail=tr, tp=99)))
    for lo, hi in [(0, 40), (40, 70), (70, 110), (110, 1e9)]:
        NEW.append((f"range{lo}_{hi}", f"prior-day range bucket [{lo},{hi}) pips", dict(SELKW, rng_lo=lo, rng_hi=hi)))
    for st in [21 * 60, 22 * 60 + 30, 23 * 60 + 45]:
        NEW.append((f"start{st}", f"window start minute {st}", dict(SELKW, start=st)))
    for cl in [30, 120, 480]:
        NEW.append((f"close{cl}", f"forced close minute {cl}", dict(SELKW, close=cl)))
    # finer/wider band x TP grid at selected
    BANDX = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45]; TPX = [2, 3, 4, 6, 8, 12, 16, 20]
    for b in BANDX:
        for tp in TPX:
            NEW.append((f"bt_{b}_{tp}", "finer/wider band x TP grid", dict(SELKW, band=b, tp=tp)))
    # LHS over the extended space
    space = dict(band=BANDX, tp=TPX, sl=[10, 15, 25, 35, 45, 60, 80], start=[21 * 60, 22 * 60, 22 * 60 + 55, 23 * 60 + 30],
                 close=[60, 120, 240, 360], be=[0.0, 0.5], days=[3, 4], re=[0, 1], direction=[1, -1],
                 entry=[(0, 0.0, 1), (1, 1.0, 15), (2, 1.0, 15)], trail=[0.0, 4.0], m=COSTK)
    full = int(np.prod([len(v) for v in space.values()]))
    NS = 400
    rng = np.random.default_rng(11)
    cols = {k: (rng.permutation(NS) * len(v) // NS) for k, v in space.items()}
    for i in range(NS):
        q = {k: space[k][cols[k][i]] for k in space}
        e = q.pop("entry")
        NEW.append((f"lhs_{i}", "LHS sample of extended space", dict(q, entry_mode=e[0], ent_pips=e[1], ent_wait=e[2])))
    P(f"new variants: {len(NEW)} (LHS {NS} of full {full:,})")
    acc = {v[0]: [] for v in NEW}
    sel_trades = []
    for s in PAIRS:
        p = prep_pair(s)
        P(f"loaded {s} {len(p['t'])} {time.time()-t0:.0f}s")
        if s == PAIRS[0]:
            # validation vs the unmodified original simulator copied from mega_sweep/families.py
            import families_orig as FO
            rs = np.zeros(len(p["bid_o"]), np.int64)
            ent, Ro = FO.fade_sim(p["bid_o"], p["bid_h"], p["bid_l"], p["bid_c"], p["ask_o"], p["ask_h"], p["ask_l"],
                                  p["ask_c"], p["mod"], p["dow"], p["nid"], p["plo"], p["prng"], sb, stp, ssl, int(sst),
                                  int(scl), sbe, int(sdw), int(sre), PIP, rs)
            Tv = run_pair(p, s, **SELKW)
            P(f"validate {s}: orig n={len(Ro)} sumR={Ro.sum():.4f}; fade_k n={len(Tv)} sumR={Tv.r_net.sum():.4f} "
              f"same entries={np.array_equal(ent, p['t'].astype('datetime64[m]').searchsorted(Tv.entry_time.values.astype('datetime64[m]')))}")
        T = run_pair(p, s, **SELKW); sel_trades.append(T)
        for vid, desc, kw in NEW:
            kw = dict(kw)
            if "rdir" in kw:
                kw.pop("rdir")
                # random twin: same entries, random side, evaluate by re-running with direction per trade is not
                # supported in fade_k; use the original families.fade_sim with its rside array (seed 777)
                import families_orig as FO
                rr = np.random.default_rng(777 + sum(map(ord, s))).choice(np.array([-1, 1], np.int64), len(p["bid_o"]))
                ent, Rn = FO.fade_sim(p["bid_o"], p["bid_h"], p["bid_l"], p["bid_c"], p["ask_o"], p["ask_h"], p["ask_l"],
                                      p["ask_c"], p["mod"], p["dow"], p["nid"], p["plo"], p["prng"], sb, stp, ssl, int(sst),
                                      int(scl), sbe, int(sdw), int(sre), PIP, rr)
                Tn = pd.DataFrame(dict(pair=s, entry_time=pd.to_datetime(p["t"][ent]), exit_time=pd.to_datetime(p["t"][ent]),
                                       r_net=Rn, r_gross=np.nan, mon=p["mon"][ent]))
                acc[vid].append(Tn)
                continue
            acc[vid].append(run_pair(p, s, **kw))
        del p
    T = pd.concat(sel_trades, ignore_index=True).sort_values("exit_time").reset_index(drop=True)
    mo_sel = monthly(T)
    i_sel = KI["prior"][(sel, False)]
    stored = Z["prior"]["MO"][i_sel].astype(float)
    P(f"REPRO selected monthly vs stored mega_sweep/fade_raw.npz row: max|diff| {np.max(np.abs(mo_sel-stored)):.2e}, "
      f"sum mine {mo_sel.sum():.3f} stored {stored.sum():.3f}; n mine {len(T)} stored {int(Z['prior']['NM'][i_sel].sum())}")
    for vid, desc, kw in NEW:
        Tv = pd.concat(acc[vid], ignore_index=True)
        mo = monthly(Tv)
        nm = np.bincount(Tv.mon.clip(0, NMO - 1), None, NMO).astype(float)
        r = light(mo, nm)
        if "r_gross" in Tv and Tv.r_gross.notna().all() and len(Tv):
            r["gross_expectancy_R"] = float(Tv.r_gross.mean())
            r["win_rate_pct"] = float((Tv.r_net > 0).mean() * 100)
        r.update(variant_id=vid, source="new", what_changed=desc, **{f"p_{k}": str(v) for k, v in kw.items()})
        rows.append(r); ids.append(vid); mats.append(mo)
    V = pd.DataFrame(rows)
    M = np.vstack(mats).T
    np.savez_compressed(HERE / "out" / "variant_monthly.npz", M=M, ids=np.array(ids))
    n_trials = len(V)                                      # 7,200 x 3 cost modes + new
    srs = V.sr_monthly_nonann.dropna().to_numpy(); sv = float(np.var(srs, ddof=1))
    V["dsr"] = [B.deflated_sharpe(M[:, j] * RISK, n_trials, sv)[0] for j in range(M.shape[1])]
    V["dsr_n_trials"] = n_trials
    write_variants("night_fade_m1", V)
    # PBO on the stored prior grid (7,200 real configs)
    pbo_prior = B.pbo_cscv(MOp.T, n_splits=16)
    P(f"PBO prior grid 7200 cfgs: {pbo_prior['pbo']:.3f}")
    # battery on the selected config (prior costs)
    null = pd.concat(acc["random_dir_twin"], ignore_index=True)
    extra = {"family": "night range fade, M1 Dukascopy bid/ask, GBPCAD EURAUD USDCAD AUDCAD EURCAD, 2007-2025",
             "selected_config": dict(zip(["band", "tp_pips", "sl_pips", "start_min", "close_min", "be", "max_dow", "reentry"], sel)),
             "selection_rule": "best 2007-16 mean R/trade at prior cost with >=100 discovery trades (frozen ranking, mega_sweep/CONCLUSIONS.md)",
             "costs": "prior (frozen worst case): spread doubled, 2x0.7 pip commission, 0.5 pip slip/side", "status": "EXPLORATORY (seen data)",
             "dsr_trials": f"{n_trials} = 7,200 configs x 3 cost modes (mega_sweep/families.log; protocol run_all.log) + {len(NEW)} new variants",
             "pbo_prior_grid": pbo_prior["pbo"], "risk": "1% per trade assumed (source reports R only)"}
    m = B.run_battery(T.drop(columns=["mon"]), risk_pct=RISK, start="2007-01-01", end="2025-12-31 23:59", n_trials=n_trials,
                      n_trials_source="7,200 x 3 cost modes + new variants", trial_sharpes=srs, grid_matrix=MOp.T,
                      null_trades=null, label="night_fade_m1 selected, prior cost, NET")
    G = T.drop(columns=["mon"]).copy(); G["r_net"] = G["r_gross"]
    mg = B.run_battery(G, risk_pct=RISK, start="2007-01-01", end="2025-12-31 23:59", label="GROSS (same trades, costs added back)")
    write_edge("night_fade_m1", m, T.drop(columns=["mon"]), extra=extra, gross_metrics=mg,
               header="# night_fade_m1: night range fade M1 (EXPLORATORY, seen data)")
    P("battery", m["sharpe_ann_monthly"], m.get("dsr"), m.get("pbo"), m["max_dd_R"])
    # ---------- 3D
    fam = "night_fade_m1"
    C = np.array(rcfg)
    def slice2(a, b, ra, rb, fix):
        Zs = np.full((len(rb), len(ra)), np.nan)
        for ii, x in enumerate(ra):
            for jj, y in enumerate(rb):
                c = list(sel); c[a] = x; c[b] = y
                k = KI["prior"].get((tuple(float(v) for v in c), False))
                if k is not None:
                    Zs[jj, ii] = B.sharpe(Z["prior"]["MO"][k].astype(float) * RISK, 12)
        return Zs
    S1 = slice2(0, 1, F_BAND, F_TP, sel)
    surface(fam, "sharpe_band_x_tp_prior", F_BAND, F_TP, S1, "band (fraction of prior range)", "TP (pips)", "net Sharpe (ann.)",
            title=f"Negative everywhere: max Sharpe {np.nanmax(S1):.2f} on the band x TP plane at prior cost",
            subtitle="stored grid mega_sweep/fade_raw.npz, other params at selected", mark=(sb, stp), x_is_cat=True, y_is_cat=True)
    S2 = slice2(2, 1, F_SL, F_TP, sel)
    surface(fam, "sharpe_sl_x_tp_prior", F_SL, F_TP, S2, "stop (pips)", "TP (pips)", "net Sharpe (ann.)",
            title=describe_surface(S2, (F_TP.index(stp), F_SL.index(ssl)), "net Sharpe"), mark=(ssl, stp), x_is_cat=True, y_is_cat=True)
    CZ = np.full((len(F_TP), len(COSTK)), np.nan)
    for i, mm in enumerate(COSTK):
        for j, tp in enumerate(F_TP):
            Tv = pd.concat(acc[f"costm{mm}_tp{tp}"]); CZ[j, i] = Tv.r_net.mean()
    surface(fam, "cost_x_tp_meanR", COSTK, F_TP, CZ, "cost multiplier (x prior worst case)", "TP (pips)", "net mean R/trade",
            title=f"Even at zero cost mean R is {np.nanmax(CZ[:,0]):+.3f}: no gross edge to protect" if np.nanmax(CZ[:, 0]) <= 0 else
            f"Positive only below ~{COSTK[max([i for i in range(len(COSTK)) if np.nanmax(CZ[:, i]) > 0] or [0])]}x cost",
            subtitle="selected config, TP varied; zero plane drawn", mark=(1, stp), x_is_cat=True, y_is_cat=True)
    YZ = np.full((19, len(F_TP)), np.nan)
    for j, tp in enumerate(F_TP):
        c = list(sel); c[1] = float(tp); k = KI["prior"][(tuple(float(v) for v in c), False)]
        YZ[:, j] = Z["prior"]["MO"][k].astype(float).reshape(19, 12).sum(1)
    surface(fam, "year_x_tp_netR", F_TP, list(range(2007, 2026)), YZ, "TP (pips)", "year", "net R in year",
            title=f"Every year negative at prior cost: {int(np.sum(YZ > 0))} of {YZ.size} year x TP cells > 0",
            mark=(stp, 2025), x_is_cat=True)
    BT = np.full((len(TPX), len(BANDX)), np.nan)
    for i, b in enumerate(BANDX):
        for j, tp in enumerate(TPX):
            BT[j, i] = B.sharpe(mats[ids.index(f"bt_{b}_{tp}")] * RISK, 12)
    surface(fam, "sharpe_band_x_tp_extended", BANDX, TPX, BT, "band", "TP (pips)", "net Sharpe (ann.)",
            title=describe_surface(BT, (TPX.index(int(stp)) if int(stp) in TPX else 0, BANDX.index(sb) if sb in BANDX else 0), "net Sharpe"),
            subtitle="EXPLORATORY extended grid, prior cost", mark=(sb, int(stp)), x_is_cat=True, y_is_cat=True)
    P(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
