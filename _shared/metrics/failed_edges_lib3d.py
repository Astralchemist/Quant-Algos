"""Shared 3D surface writer: interactive Plotly HTML + static matplotlib mplot3d PNG.

    import sys; sys.path.insert(0, "~/failed-edges/models3d")
    from lib3d import surface
    surface("mega_zfade", "sharpe_look_x_ez", x=LOOK, y=EZ, Z=Z,  # Z shape (len(y), len(x))
            xlabel="lookback (h)", ylabel="entry z", zlabel="net Sharpe (ann.)",
            title="No plateau: Sharpe > 0 only on isolated cells", mark=(168, 2.5), zero_plane=True)

HTML uses include_plotlyjs='directory' semantics with ONE shared copy at models3d/plotly.min.js:
Plotly writes `<script src="plotly.min.js">`; we point it to "../plotly.min.js" and keep no per-family copy.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np

ROOT = Path("~/failed-edges/models3d")
SHARED_JS = ROOT / "plotly.min.js"


def _ensure_shared_js():
    if not SHARED_JS.exists():
        from plotly.offline import get_plotlyjs
        SHARED_JS.write_text(get_plotlyjs())


def surface(family: str, name: str, x, y, Z, xlabel: str, ylabel: str, zlabel: str, title: str,
            mark=None, zero_plane: bool = True, subtitle: str = "", x_is_cat: bool = False,
            y_is_cat: bool = False, extra_note: str = ""):
    """Write models3d/<family>/<name>.html (+ .png + .json data). Z has shape (len(y), len(x)); NaN = no trades."""
    import plotly.graph_objects as go
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = ROOT / family
    d.mkdir(parents=True, exist_ok=True)
    _ensure_shared_js()
    Z = np.asarray(Z, dtype=float)
    xs = list(x); ys = list(y)
    xv = np.arange(len(xs)) if x_is_cat else np.asarray(xs, float)
    yv = np.arange(len(ys)) if y_is_cat else np.asarray(ys, float)
    full_title = title + (f"<br><sub>{subtitle}</sub>" if subtitle else "")

    fig = go.Figure()
    fig.add_trace(go.Surface(x=xv, y=yv, z=Z, colorscale="RdBu", cmid=0.0, name=zlabel,
                             colorbar=dict(title=zlabel), hovertemplate=f"{xlabel}=%{{x}}<br>{ylabel}=%{{y}}<br>{zlabel}=%{{z:.4f}}<extra></extra>"))
    if zero_plane:
        fig.add_trace(go.Surface(x=xv, y=yv, z=np.zeros_like(Z), showscale=False, opacity=0.35,
                                 colorscale=[[0, "grey"], [1, "grey"]], name="zero", hoverinfo="skip"))
    if mark is not None:
        mx, my = mark
        ix = xs.index(mx) if x_is_cat else int(np.argmin(np.abs(xv - float(mx))))
        iy = ys.index(my) if y_is_cat else int(np.argmin(np.abs(yv - float(my))))
        fig.add_trace(go.Scatter3d(x=[xv[ix]], y=[yv[iy]], z=[Z[iy, ix]], mode="markers+text",
                                   marker=dict(size=7, color="black", symbol="diamond"),
                                   text=["selected"], name="selected config"))
    scene = dict(xaxis_title=xlabel, yaxis_title=ylabel, zaxis_title=zlabel)
    if x_is_cat:
        scene["xaxis"] = dict(title=xlabel, tickvals=list(xv), ticktext=[str(v) for v in xs])
    if y_is_cat:
        scene["yaxis"] = dict(title=ylabel, tickvals=list(yv), ticktext=[str(v) for v in ys])
    fig.update_layout(title=full_title, scene=scene, margin=dict(l=0, r=0, t=70, b=0), height=720)
    html = d / f"{name}.html"
    fig.write_html(str(html), include_plotlyjs="directory", full_html=True)
    # point at the single shared copy and drop any per-family copy
    txt = html.read_text().replace('src="plotly.min.js"', 'src="../plotly.min.js"')
    html.write_text(txt)
    local = d / "plotly.min.js"
    if local.exists():
        local.unlink()

    fig2 = plt.figure(figsize=(10, 7.5))
    ax = fig2.add_subplot(111, projection="3d")
    XX, YY = np.meshgrid(xv, yv)
    Zm = np.ma.masked_invalid(Z)
    lim = np.nanmax(np.abs(Z)) if np.isfinite(Z).any() else 1.0
    ax.plot_surface(XX, YY, Zm, cmap="RdBu", vmin=-lim, vmax=lim, edgecolor="k", linewidth=0.2, alpha=0.9)
    if zero_plane:
        ax.plot_surface(XX, YY, np.zeros_like(Z), color="grey", alpha=0.25)
    if mark is not None:
        ax.scatter([xv[ix]], [yv[iy]], [Z[iy, ix]], color="black", s=60, marker="D", depthshade=False)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.set_zlabel(zlabel)
    if x_is_cat:
        ax.set_xticks(xv); ax.set_xticklabels([str(v) for v in xs], fontsize=7)
    if y_is_cat:
        ax.set_yticks(yv); ax.set_yticklabels([str(v) for v in ys], fontsize=7)
    ax.set_title(title + ("\n" + subtitle if subtitle else ""), fontsize=10)
    fig2.tight_layout()
    fig2.savefig(d / f"{name}.png", dpi=110)
    plt.close(fig2)
    (d / f"{name}.json").write_text(json.dumps({
        "title": title, "subtitle": subtitle, "x": [str(v) for v in xs], "y": [str(v) for v in ys],
        "Z": [[None if not np.isfinite(v) else float(v) for v in row] for row in Z],
        "xlabel": xlabel, "ylabel": ylabel, "zlabel": zlabel, "mark": [str(m) for m in mark] if mark else None,
        "note": extra_note}, indent=0))
    return html


def describe_surface(Z, selected=None, zname="value"):
    """Words for a title: share of cells > 0, plateau test (selected cell's 3x3 neighbourhood all > 0)."""
    Z = np.asarray(Z, float)
    f = np.isfinite(Z)
    pos = float(np.mean(Z[f] > 0)) if f.any() else float("nan")
    s = f"{zname} > 0 on {pos*100:.0f}% of cells"
    if selected is not None:
        iy, ix = selected
        nb = Z[max(iy - 1, 0):iy + 2, max(ix - 1, 0):ix + 2]
        nb = nb[np.isfinite(nb)]
        plateau = nb.size > 0 and bool(np.all(nb > 0))
        s = ("Plateau around the selected cell; " if plateau else "No plateau around the selected cell; ") + s
    return s
