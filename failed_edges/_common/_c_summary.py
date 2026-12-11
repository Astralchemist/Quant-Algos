import json, glob
from pathlib import Path
M = Path("~/failed-edges/metrics")
for fam in ["trend_xasset", "crypto_carry", "fx_carry", "index_trend", "leadlag", "ict", "continuation", "intraday_confluence", "level_map"]:
    for p in sorted(glob.glob(str(M / fam / "**/metrics.json"), recursive=True)):
        n = json.load(open(p))["net"]
        print(f"{p.replace(str(M)+'/', ''):45s} E={n.get('expectancy_R') or n.get('mean_monthly_R')!s:.8} Sh={n.get('sharpe_ann_monthly')!s:.6} "
              f"DSR={n.get('dsr')!s:.8} DSRalt={n.get('dsr_alt_null_variance')!s:.8} PBO={n.get('pbo')!s:.6} "
              f"DD%={n.get('max_dd_pct')!s:.6} DDR={n.get('max_dd_R')!s:.7} N={n.get('dsr_n_trials')} Vendor-F1={n.get('scrambled_percentile')!s:.5}")
    import os
    print("   models3d:", len(glob.glob(f"~/failed-edges/models3d/{fam}/*.html")), "html", len(glob.glob(f"~/failed-edges/models3d/{fam}/*.png")), "png")
