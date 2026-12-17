# Frozen scoring for PREREGISTERED_yes_side.md. Run once: python3 prereg_eval.py <datadir>
import json, bisect, math, statistics as st, collections, datetime as dt, os, sys
import numpy as np
D=sys.argv[1] if len(sys.argv)>1 else os.path.expanduser("~/kalshi/data2")
SEED=20261106; NBOOT=10000; BE=0.50
def pt(s):
    s=s.replace('Z','')
    for f in ('%Y-%m-%dT%H:%M:%S.%f','%Y-%m-%dT%H:%M:%S'):
        try: return dt.datetime.strptime(s,f).replace(tzinfo=dt.timezone.utc).timestamp()
        except ValueError: pass
    return None
books=[json.loads(l) for l in open(f"{D}/books.jsonl")]
trades=[json.loads(l) for l in open(f"{D}/trades.jsonl")]
B=collections.defaultdict(list)
for b in books: B[b["tk"]].append(b)
for v in B.values(): v.sort(key=lambda r:r["ts"])
IDX={k:[r["ts"] for r in v] for k,v in B.items()}
def mid(tk,t):
    if tk not in IDX: return None
    i=bisect.bisect_left(IDX[tk],t)
    if i>=len(IDX[tk]): i=len(IDX[tk])-1
    r=B[tk][i]
    return (r["bb"]+r["ba"])/2 if abs(r["ts"]-t)<=30 else None
T0=min(r["ts"] for r in books)
recs=[]
for t in trades:
    ts=pt(t["ct"])
    if ts is None or ts<T0: continue
    m0=mid(t["tk"],ts)
    if m0 is None: continue
    r={"tk":t["tk"],"ev":t["tk"].rsplit("-",1)[0],"ts":ts,"m0":m0,"c":t["c"],"side":t["side"],
       "hr":dt.datetime.fromtimestamp(ts,dt.timezone.utc).hour,"blk":int((ts-T0)//86400)}
    for h in (30,60,120,300):
        m1=mid(t["tk"],ts+h)
        r[f"mk{h}"]=None if m1 is None else ((m1-m0) if t["side"]=="yes" else -(m1-m0))*100
    recs.append(r)

def sel(side=None,h=300,f=lambda r:True):
    return [r for r in recs if r[f"mk{h}"] is not None and (side is None or r["side"]==side) and f(r)]
def mean(rs,h=300): return st.mean(r[f"mk{h}"] for r in rs) if rs else float("nan")
def clusters(rs,h=300):
    g=collections.defaultdict(lambda:[0.0,0])
    for r in rs: g[r["ev"]][0]+=r[f"mk{h}"]; g[r["ev"]][1]+=1
    return list(g.keys()),np.array([v[0] for v in g.values()]),np.array([v[1] for v in g.values()])
def boot_mean(rs,h=300):
    _,s,n=clusters(rs,h); rng=np.random.default_rng(SEED); k=len(s)
    idx=rng.integers(0,k,(NBOOT,k)); b=s[idx].sum(1)/n[idx].sum(1)
    return np.percentile(b,2.5),np.percentile(b,97.5)
def boot_diff(a,b,h=300):
    # resample events jointly so both sides of an event move together
    evs=sorted({r["ev"] for r in a}|{r["ev"] for r in b}); ix={e:i for i,e in enumerate(evs)}
    sa=np.zeros(len(evs)); na=np.zeros(len(evs)); sb=np.zeros(len(evs)); nb=np.zeros(len(evs))
    for r in a: sa[ix[r["ev"]]]+=r[f"mk{h}"]; na[ix[r["ev"]]]+=1
    for r in b: sb[ix[r["ev"]]]+=r[f"mk{h}"]; nb[ix[r["ev"]]]+=1
    rng=np.random.default_rng(SEED); k=len(evs); idx=rng.integers(0,k,(NBOOT,k))
    d=sa[idx].sum(1)/na[idx].sum(1)-sb[idx].sum(1)/nb[idx].sum(1)
    return np.percentile(d,2.5),np.percentile(d,97.5)

span=(max(r["ts"] for r in books)-T0)/3600
print(f"=== PRE-REGISTERED EVAL yes_side | {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M UTC} | data={D}")
print(f"books={len(books):,} trades={len(trades):,} scored={len(recs):,} markets={len(B)} span={span:.2f}h events={len({r['ev'] for r in recs})}\n")

Y=sel("yes"); N=sel("no")
lo,hi=boot_mean(Y); p1=len(Y)>=2000 and hi<BE
print(f"P1 YES-taker 300s: n={len(Y)} mean={mean(Y):.3f}c cluster95=[{lo:.3f},{hi:.3f}]  need n>=2000 & hi<{BE} -> {'PASS' if p1 else 'FAIL'}")

ok=0; qual=0; parts=[]
for k in range(3):
    rs=[r for r in Y if r["blk"]==k]
    if len(rs)>=300:
        qual+=1; m=mean(rs); ok+=m<BE; parts.append(f"blk{k}: n={len(rs)} mean={m:.3f}")
    else: parts.append(f"blk{k}: n={len(rs)} (n<300, not counted)")
p2=qual>=2 and ok>=2
print(f"P2 per-24h blocks: {'; '.join(parts)}  need >=2 of 3 below {BE} -> {'PASS' if p2 else 'FAIL'}")

dlo,dhi=boot_diff(N,Y); p3=dlo>0
print(f"P3 NO-YES 300s: NO n={len(N)} mean={mean(N):.3f}  diff={mean(N)-mean(Y):.3f} cluster95=[{dlo:.3f},{dhi:.3f}]  need lo>0 -> {'PASS' if p3 else 'FAIL'}")

C=sel("yes",f=lambda r:0.35<=r["m0"]<0.65); p4=len(C)>=300 and mean(C)<BE
print(f"P4 YES-taker 300s, mid 0.35-0.65: n={len(C)} mean={mean(C):.3f}  need n>=300 & mean<{BE} -> {'PASS' if p4 else 'FAIL'}")

v="CONFIRMED" if (p1 and p2 and p3 and p4) else "REJECTED"
print(f"\nVERDICT: {v}\n")

print("---- reported, not judged ----")
for h in (30,60,120,300):
    y=sel("yes",h); n=sel("no",h); a=sel(None,h)
    print(f"  {h:4d}s  all n={len(a)} {mean(a,h):.3f} | yes n={len(y)} {mean(y,h):.3f} | no n={len(n)} {mean(n,h):.3f}")
w=[(r["mk300"],r["c"]) for r in Y]
if w: print(f"  YES 300s contract-weighted mean: {sum(a*c for a,c in w)/sum(c for _,c in w):.3f}c")
def brk(name,key):
    g=collections.defaultdict(list)
    for r in Y: g[key(r)].append(r)
    print(f"\n  YES-taker 300s by {name}")
    for k,rs in sorted(g.items(),key=lambda x:str(x[0])):
        if len(rs)>=30: print(f"    {str(k):22} n={len(rs):6d} mean={mean(rs):7.3f}")
brk("hour UTC",lambda r:f"{r['hr']:02d}")
brk("city",lambda r:r["tk"].split("-")[0])
brk("mid bucket",lambda r:"<0.10" if r["m0"]<0.10 else "0.10-0.35" if r["m0"]<0.35 else "0.35-0.65" if r["m0"]<0.65 else "0.65-0.90" if r["m0"]<0.90 else ">0.90")
