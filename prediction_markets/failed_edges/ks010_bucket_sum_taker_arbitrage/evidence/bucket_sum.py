"""Bucket-sum consistency on Kalshi daily-high events (xsec cross-section, DISCOVERY window only: ts < T0 + 4 days).

Each city-date event is a set of mutually exclusive buckets; exactly one settles YES, so a full set is worth $1.00.
  BUY-ALL  arb: every bucket has an ask and  sum(ask)  + taker fees < 1  -> buy one YES of each, collect $1.
  SELL-ALL arb: every bucket has a bid  and  sum(bid)  - taker fees > 1  -> sell one YES of each, pay $1.
Taker fee per contract = 0.07 * p * (1 - p) (Kalshi general schedule; real fee rounds UP to the cent per order,
so small orders pay more: the "net" here is optimistic). Depth is not in xsec, so tradable size is unknown.
"""
import json, collections, datetime as dt, statistics as st
D = "~/kalshi/data2"
FEE = lambda p: 0.07 * p * (1 - p)

T0 = None
with open(f"{D}/books.jsonl") as fh:
    for i, l in enumerate(fh):
        ts = json.loads(l)["ts"]; T0 = ts if T0 is None else min(T0, ts)
        if i > 5000: break
CUT = T0 + 4 * 86400

snap = collections.defaultdict(list)          # (round ts, event) -> rows
for l in open(f"{D}/xsec.jsonl"):
    try: r = json.loads(l)
    except Exception: continue
    if r["ts"] >= CUT: continue
    snap[(round(r["ts"]), r["ev"])].append(r)

def lo(r):  # lower bound of bucket for ordering
    return -1e9 if r["fs"] is None else r["fs"]

rows = []; bad = 0
for (ts, ev), rs in snap.items():
    rs = sorted(rs, key=lo)
    # completeness: exactly one lower tail (fs None), one upper tail (cap None), contiguous middle
    if not (rs[0]["fs"] is None and rs[-1]["cap"] is None) or len({r["tk"] for r in rs}) != len(rs):
        bad += 1; continue
    asks = [r["ba"] for r in rs]; bids = [r["bb"] for r in rs]
    has_all_ask = all(a > 0 for a in asks); has_all_bid = all(b > 0 for b in bids)
    sa = sum(asks); sb = sum(bids)
    rows.append(dict(ts=ts, ev=ev, city=ev.split("-")[0], n=len(rs),
                     buy_gross=(1 - sa) if has_all_ask else None,
                     buy_net=(1 - sa - sum(FEE(a) for a in asks)) if has_all_ask else None,
                     sell_gross=(sb - 1) if has_all_bid else None,
                     sell_net=(sb - 1 - sum(FEE(b) for b in bids)) if has_all_bid else None,
                     mid_sum=sum((a + b) / 2 for a, b in zip(asks, bids)),
                     oi=sum(r["oi"] or 0 for r in rs)))

print(f"DISCOVERY xsec: {dt.datetime.utcfromtimestamp(min(r['ts'] for r in rows)):%m-%d %H:%M} -> "
      f"{dt.datetime.utcfromtimestamp(max(r['ts'] for r in rows)):%m-%d %H:%M} UTC")
print(f"snapshots {len(rows):,} (skipped incomplete {bad:,}), events {len({r['ev'] for r in rows})}, "
      f"buckets/event {collections.Counter(r['n'] for r in rows).most_common(3)}")
ms = [r["mid_sum"] for r in rows]
print(f"sum of mids: median {st.median(ms):.3f}  5%-95% [{sorted(ms)[len(ms)//20]:.3f}, {sorted(ms)[-len(ms)//20]:.3f}]")

def report(kind):
    g = [r for r in rows if r[f"{kind}_gross"] is not None]
    print(f"\n== {kind.upper()}-ALL: snapshots with every leg quoted: {len(g):,} of {len(rows):,}")
    if not g: return
    gross = [r[f"{kind}_gross"] for r in g]
    print(f"   gross edge per $1 set: median {st.median(gross)*100:.2f}c, best {max(gross)*100:.2f}c")
    for name, key in (("gross > 0", f"{kind}_gross"), ("net of taker fees > 0", f"{kind}_net")):
        hit = [r for r in g if r[key] > 1e-9]
        print(f"   {name:22}: {len(hit):6,} snapshots ({100*len(hit)/len(g):.2f}%), {len({r['ev'] for r in hit})} events", end="")
        if hit:
            e = [r[key] * 100 for r in hit]
            print(f", edge median {st.median(e):.2f}c max {max(e):.2f}c")
        else:
            print()
        if hit and "net" in key:
            # persistence: consecutive 30s snapshots of the same event still in arb
            byev = collections.defaultdict(list)
            for r in hit: byev[r["ev"]].append(r["ts"])
            runs = []
            for ev, ts in byev.items():
                ts.sort(); cur = 1
                for a, b in zip(ts, ts[1:]):
                    if b - a <= 45: cur += 1
                    else: runs.append(cur); cur = 1
                runs.append(cur)
            print(f"   persistence (x30s): median {st.median(runs)} snapshots, max {max(runs)} (~{max(runs)*30/60:.0f} min), runs {len(runs)}")
            byc = collections.Counter(r["city"] for r in hit)
            print(f"   by city: {dict(byc.most_common())}")
            print("   top 5 by edge:")
            for r in sorted(hit, key=lambda r: -r[key])[:5]:
                print(f"     {dt.datetime.utcfromtimestamp(r['ts']):%m-%d %H:%M:%S} {r['ev']:22} net {r[key]*100:.2f}c  gross {r[f'{kind}_gross']*100:.2f}c  legs {r['n']}  OI {r['oi']:.0f}")
report("buy"); report("sell")
