"""Re-render a surface from its saved JSON with a corrected title (data unchanged). usage: _c_retitle.py fam/name 'new title'"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, "~/failed-edges/models3d")
from lib3d import surface

fam_name, title = sys.argv[1], sys.argv[2]
fam, name = fam_name.split("/")
d = json.load(open(f"~/failed-edges/models3d/{fam}/{name}.json"))


def num(v):
    try:
        return [float(x) for x in v], False
    except ValueError:
        return list(v), True


x, xc = num(d["x"]); y, yc = num(d["y"])
Z = np.array([[np.nan if v is None else v for v in r] for r in d["Z"]], float)
mark = None
if d.get("mark"):
    mx, my = d["mark"]
    mark = (mx if xc else float(mx), my if yc else float(my))
surface(fam, name, x, y, Z, d["xlabel"], d["ylabel"], d["zlabel"], title, mark=mark, subtitle=d.get("subtitle", ""),
        x_is_cat=xc, y_is_cat=yc, extra_note=d.get("note", ""))
print("retitled", fam_name)
