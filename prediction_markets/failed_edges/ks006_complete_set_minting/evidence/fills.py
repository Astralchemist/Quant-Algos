import urllib.request, json, collections, statistics as st, datetime as dt, re
UA={"User-Agent":"Mozilla/5.0"}; B="https://api.elections.kalshi.com/trade-api/v2"
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25))
def pt(s):
    s=s.replace('Z','')
    for f in ('%Y-%m-%dT%H:%M:%S.%f','%Y-%m-%dT%H:%M:%S'):
        try: return dt.datetime.strptime(s,f).replace(tzinfo=dt.timezone.utc).timestamp()
        except ValueError: pass
EVENTS=[]
for s in ("KXHIGHMIA","KXHIGHLAX","KXHIGHTATL","KXHIGHNY"):
    try: ms=get(f"{B}/markets?series_ticker={s}&status=open&limit=200")["markets"]
    except Exception: continue
    ev=collections.defaultdict(list)
    for m in ms: ev[m["ticker"].rsplit("-",1)[0]].append(m)
    for e,legs in ev.items():
        if len(legs)==6: EVENTS.append((e,legs))
print("="*84); print("LEG CO-ARRIVAL — can a complete set actually fill?"); print("="*84)
print(f"{'event':24} {'legs':>5} {'trades':>7} {'legs/60s win':>13} {'all-6 wins':>11} {'>=4 legs':>9}")
summary=[]
for e,legs in EVENTS:
    arr=collections.defaultdict(list); tot=0
    for m in legs:
        try: tr=get(f"{B}/markets/trades?ticker={m['ticker']}&limit=200").get("trades",[])
        except Exception: tr=[]
        for t in tr:
            ts=pt(t["created_time"])
            if ts: arr[m["ticker"]].append(ts); tot+=1
    if tot<40: continue
    allts=sorted(t for v in arr.values() for t in v)
    if not allts: continue
    t0,t1=allts[0],allts[-1]
    wins=collections.defaultdict(set)
    for tk,v in arr.items():
        for t in v: wins[int((t-t0)//60)].add(tk)
    counts=[len(s) for s in wins.values()]
    if not counts: continue
    all6=100*sum(1 for c in counts if c==6)/len(counts)
    ge4=100*sum(1 for c in counts if c>=4)/len(counts)
    summary.append((e,len(legs),tot,st.mean(counts),all6,ge4))
    print(f"{e[:24]:24} {len(legs):5d} {tot:7d} {st.mean(counts):13.2f} {all6:10.1f}% {ge4:8.1f}%")
print("\n"+"="*84); print("DUAL HEDGE: rest 6 maker bids, TAKE the legs that don't fill"); print("="*84)
print(f"{'maker legs filled':>18} {'legs to take':>13} {'completion cost':>16} {'net @6c margin':>16} {'viable':>8}")
SPREAD_LEG=0.012; 
for filled in (6,5,4,3,2):
    take=6-filled
    # taking a leg costs the full spread on that leg + taker fee (~p=0.15 typical)
    cost=take*(SPREAD_LEG + 0.07*0.15*0.85)
    net=0.06-cost
    print(f"{filled:>18} {take:13d} {cost:15.4f}$ {net:+15.4f}$ {'YES' if net>0 else 'no':>8}")
print("""
  break-even is at ~4 of 6 maker fills. above that, dual hedging works:
  you complete the set by crossing on the stragglers and still keep margin.
  below it, completion cost exceeds the whole set margin.""")
