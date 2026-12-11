"""Extension variants built from the existing ones (same rule): stopfill=price twins, cost levels, sweeps."""
import copy


def stopfill_twins(V):
    out = []
    for v in V:
        w = copy.deepcopy(v)
        w["vid"] = v["vid"].replace("_obs", "_obs_stopprice"); w["src"] = "extension"
        w["lean"]["stopfill"] = "price"; w["note"] = "diagnostic: stop fills at the stop (or gap open), as our simulators"
        out.append(w)
    return out


def cost_twins(v):
    out = []
    for c in ("zero", "x2"):
        w = copy.deepcopy(v)
        w["vid"] = v["vid"].replace("_obs", f"_{c}"); w["cost"] = c; w["src"] = "extension"
        w["note"] = {"zero": "mid fills, no commission, no swap", "x2": "2x observed spread + 0.5 pip/side + $7/lot"}[c]
        out.append(w)
    return out


def sweep(base, vid, lean=None, ours=None, note=""):
    w = copy.deepcopy(base)
    w["vid"] = vid; w["src"] = "extension"; w["note"] = note
    w["lean"].update(lean or {})
    if ours is False:
        w["ours"] = None
    elif ours:
        w["ours"] = (w["ours"][0], {**w["ours"][1], **ours})
    return w
