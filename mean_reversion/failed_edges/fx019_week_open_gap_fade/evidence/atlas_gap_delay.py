"""EXPLORATORY discovery (2011-2018 only): week-open gap fade with delayed entry,
so entry avoids the rollover/open spread. Exit at entry+H or when the gap is filled."""
import numpy as np, pandas as pd, sys
sys.argv=["x"]
import atlas as A
rows=[]
for sym in A.PAIRS:
    d=A.load(sym); tm=d["tm"]
    gi=np.flatnonzero(np.r_[False,np.diff(tm)>24*60])
    for i in gi:
        yr=d["year"][i]
        if yr<2011 or yr>2018: continue
        prev=d["c"][i-1]; sig=d["sig1"][i-1]*np.sqrt(60)
        gap=(d["o"][i]-prev)/A.PIP
        if not np.isfinite(sig) or sig<=0: continue
        for delay in (0,30,60,120,240):
            e=np.searchsorted(tm,tm[i]+delay)
            if e>=len(tm)-1: continue
            side=-np.sign(gap)
            for H in (240,480,1440):
                j=np.searchsorted(tm,tm[e]+H); j=min(j,len(tm)-1)
                seg_c=d["c"][e:j+1]
                # gap-fill exit: price returns to Friday close
                fill=np.flatnonzero((seg_c-prev)*np.sign(gap)<=0)
                x=e+fill[0] if len(fill) else j
                g=side*(d["c"][x]-d["o"][e])/A.PIP
                cost=(d["spr"][e]+d["spr"][x])/2+d["comm"]+0.3
                rows.append(dict(sym=sym,yr=yr,z=abs(gap)/sig,gap=abs(gap),delay=delay,H=H,gross=g,cost=cost,net=g-cost,
                                 left=(d["c"][e]-prev)*np.sign(gap)/A.PIP))
df=pd.DataFrame(rows); df.to_csv("gap_delay_disc.csv",index=False)
for zmin in (0,1,2):
    print(f"\n|gap| >= {zmin} sigma60")
    t=df[df.z>=zmin].groupby(["delay","H"]).agg(n=("net","size"),gap=("gap","median"),left=("left","median"),gross=("gross","mean"),cost=("cost","mean"),net=("net","mean"),
        win=("net",lambda x:(x>0).mean()),t=("net",lambda x:x.mean()/x.std()*np.sqrt(len(x))))
    print(t.round(2).to_string())
