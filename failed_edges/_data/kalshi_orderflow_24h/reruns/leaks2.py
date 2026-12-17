import json, bisect, math, statistics as st, collections, datetime as dt, os
def pt(s):
    s=s.replace('Z','')
    for f in ('%Y-%m-%dT%H:%M:%S.%f','%Y-%m-%dT%H:%M:%S'):
        try: return dt.datetime.strptime(s,f).replace(tzinfo=dt.timezone.utc).timestamp()
        except ValueError: pass
    return None
import itertools as _it  # [failed-edges] first 787,897 / 27,996 rows = run 5 state (RUNS.md #5/#6: ~20 min appended later)
books=[json.loads(l) for l in _it.islice(open("~/kalshi/data/books.jsonl"),787897)]
trades=[json.loads(l) for l in _it.islice(open("~/kalshi/data/trades.jsonl"),27996)] if os.path.exists("~/kalshi/data/trades.jsonl") else []
B=collections.defaultdict(list)
for b in books: B[b["tk"]].append(b)
for v in B.values(): v.sort(key=lambda r:r["ts"])
IDX={k:[r["ts"] for r in v] for k,v in B.items()}
def snap(tk,t):
    if tk not in IDX: return None
    i=bisect.bisect_left(IDX[tk],t)
    if i>=len(IDX[tk]): i=len(IDX[tk])-1
    r=B[tk][i]
    return r if abs(r["ts"]-t)<=30 else None
def mid(tk,t):
    r=snap(tk,t); return None if r is None else (r["bb"]+r["ba"])/2
span=(max(r["ts"] for r in books)-min(r["ts"] for r in books))/3600 if books else 0
now=dt.datetime.now(dt.timezone.utc)
print(f"=== {now:%Y-%m-%d %H:%M UTC} | books={len(books):,} trades={len(trades):,} markets={len(B)} span={span:.2f}h ===\n")

# build markout records once
recs=[]
for t in trades:
    ts=pt(t["ct"])
    if ts is None: continue
    m0=mid(t["tk"],ts)
    if m0 is None: continue
    row={"tk":t["tk"],"ts":ts,"m0":m0,"c":t["c"],"side":t["side"],"yp":t["yp"],
         "hr":dt.datetime.fromtimestamp(ts,dt.timezone.utc).hour,"blk":t.get("blk")}
    for h in (30,60,120,300):
        m1=mid(t["tk"],ts+h)
        row[f"mk{h}"]=None if m1 is None else ((m1-m0) if t["side"]=="yes" else -(m1-m0))*100
    recs.append(row)
import csv as _csv  # [failed-edges] dump markout records
_w=_csv.DictWriter(open("recs.csv","w"),fieldnames=list(recs[0].keys())); _w.writeheader(); _w.writerows(recs)
def stats(vals):
    v=[x for x in vals if x is not None]
    if len(v)<2: return None
    m=st.mean(v); s=st.pstdev(v) if len(v)<3 else st.stdev(v)
    se=s/math.sqrt(len(v)); return dict(n=len(v),mean=m,se=se,ci=1.96*se,med=st.median(v),
                                        pos=100*sum(1 for x in v if x>0)/len(v))
print("MARKOUT (cents, taker view; positive = maker adversely selected)")
print(f"{'horizon':>8} {'n':>7} {'mean':>8} {'95% CI':>16} {'median':>8} {'%>0':>7} {'signif':>7}")
cur={}
for h in (30,60,120,300):
    s=stats([r[f"mk{h}"] for r in recs])
    if not s: print(f"{h:7d}s    (insufficient)"); continue
    cur[h]=s
    sig = "YES" if abs(s["mean"])>s["ci"] else "no"
    print(f"{h:7d}s {s['n']:7d} {s['mean']:8.3f} [{s['mean']-s['ci']:6.3f},{s['mean']+s['ci']:6.3f}] {s['med']:8.3f} {s['pos']:6.1f}% {sig:>7}")

# ---- stabilization check vs history
HIST="leaks_history_LOCAL.jsonl"  # [failed-edges] local, never the source file
prev=None
if os.path.exists(HIST):
    ls=[json.loads(l) for l in open(HIST)]
    if ls: prev=ls[-1]
print("\nSTABILIZATION")
stable_all=True
for h in (30,60,120,300):
    if h not in cur: stable_all=False; continue
    s=cur[h]; tag=[]
    if s["n"]<500: tag.append(f"n={s['n']}<500"); stable_all=False
    if s["ci"]>0.05: tag.append(f"CI±{s['ci']:.3f}>0.05"); stable_all=False
    if prev and str(h) in prev.get("mk",{}):
        d=abs(s["mean"]-prev["mk"][str(h)]["mean"])
        tag.append(f"Δ vs last={d:+.3f}c")
        if d>s["ci"]: stable_all=False
    print(f"  {h:4d}s: {'; '.join(tag) if tag else 'n ok, CI ok'}")
print(f"  => {'*** MARKOUT STABILIZED ***' if stable_all and cur else 'not yet stable'}")

# ---- patterns
def brk(name,keyfn,h=120,minn=15):
    g=collections.defaultdict(list)
    for r in recs:
        if r.get(f"mk{h}") is not None: g[keyfn(r)].append(r[f"mk{h}"])
    rows=[(k,stats(v)) for k,v in g.items() if len(v)>=minn]
    if not rows: return
    print(f"\n{name} (markout@{h}s)")
    print(f"  {'bucket':26} {'n':>6} {'mean':>8} {'95% CI':>16} {'%>0':>7}")
    for k,s in sorted(rows,key=lambda x:-x[1]["mean"]):
        print(f"  {str(k)[:26]:26} {s['n']:6d} {s['mean']:8.3f} [{s['mean']-s['ci']:6.3f},{s['mean']+s['ci']:6.3f}] {s['pos']:6.1f}%")
brk("BY HOUR (UTC)", lambda r:f"{r['hr']:02d}:00")
brk("BY MID-PRICE BUCKET", lambda r:("extreme <0.10" if r["m0"]<0.10 else "low 0.10-0.35" if r["m0"]<0.35
        else "centre 0.35-0.65" if r["m0"]<0.65 else "high 0.65-0.90" if r["m0"]<0.90 else "extreme >0.90"))
brk("BY TRADE SIZE", lambda r:("1-4" if r["c"]<5 else "5-19" if r["c"]<20 else "20-99" if r["c"]<100 else "100+"))
brk("BY CITY", lambda r:r["tk"].split("-")[0])
brk("BY TAKER SIDE", lambda r:r["side"])

# ---- depth withdrawal + coupling
pre=[];base=[]
for tk,v in B.items():
    for i in range(3,len(v)):
        moved=(v[i]["bb"],v[i]["ba"])!=(v[i-1]["bb"],v[i-1]["ba"])
        d0=v[i-3]["bsz"]+v[i-3]["asz"]; d1=v[i-1]["bsz"]+v[i-1]["asz"]
        if d0<=0: continue
        (pre if moved else base).append((d1-d0)/d0)
print("\nDEPTH WITHDRAWAL BEFORE QUOTE MOVES")
if len(pre)>=20:
    sp,sb=stats([x*100 for x in pre]),stats([x*100 for x in base])
    print(f"  before move: {sp['mean']:+.1f}% (n={sp['n']}, CI±{sp['ci']:.1f})")
    print(f"  no move:     {sb['mean']:+.1f}% (n={sb['n']}, CI±{sb['ci']:.1f})")
    print(f"  => {'LEAK: depth pulls ahead of moves' if sp['mean']+sp['ci'] < sb['mean']-sb['ci'] else 'no significant pre-move withdrawal'}")
else: print(f"  (n={len(pre)}, need 20+)")
tt=collections.defaultdict(list)
for t in trades:
    ts=pt(t["ct"])
    if ts: tt[t["tk"]].append(ts)
for v in tt.values(): v.sort()
mv=nomv=mvt=nomvt=0
for tk,v in B.items():
    arr=tt.get(tk,[])
    for i in range(1,len(v)):
        moved=(v[i]["bb"],v[i]["ba"])!=(v[i-1]["bb"],v[i-1]["ba"])
        had=bisect.bisect_right(arr,v[i]["ts"])>bisect.bisect_left(arr,v[i-1]["ts"])
        if moved: mv+=1; mvt+=had
        else: nomv+=1; nomvt+=had
print("\nTRADE -> QUOTE-MOVE COUPLING")
if mv>=20:
    a,b=100*mvt/mv,100*nomvt/max(nomv,1)
    print(f"  quote moved:     {mv:6d} intervals, {a:5.1f}% had a trade")
    print(f"  quote unchanged: {nomv:6d} intervals, {b:5.1f}% had a trade   (lift {a/max(b,1e-9):.1f}x)")
else: print(f"  (quote moves={mv}, need 20+)")

with open(HIST,"a") as f:
    f.write(json.dumps({"t":now.isoformat(),"books":len(books),"trades":len(trades),"span_h":span,
        "mk":{str(h):{"n":s["n"],"mean":s["mean"],"ci":s["ci"]} for h,s in cur.items()},
        "stable":bool(stable_all and cur)})+"\n")
print(f"\n[logged to {HIST}]")
