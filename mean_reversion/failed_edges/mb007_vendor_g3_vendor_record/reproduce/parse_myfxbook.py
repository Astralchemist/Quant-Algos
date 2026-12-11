"""Turn scraped MyFxBook pages into one standard layout per system.

Input  (per system):  <src>/<slug>/general.json, stats.json, hist/p*.html
Output (per system):  systems/<slug>/trades.csv   full public history, server time
                      systems/<slug>/info.md      vendor description + headline stats

usage: python3 parse_myfxbook.py <src_dir> <systems_dir>
"""
from __future__ import annotations

import csv
import glob
import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path

DATE = re.compile(r"\d\d\.\d\d\.\d{4} \d\d:\d\d")
DURATION = re.compile(r"^(\d+d ?)?(\d+h ?)?(\d+m ?)?(\d+s)?$")


def cells(row: str) -> list[str]:
    return [html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
            for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]


def num(s: str) -> float | None:
    try:
        return float(s.replace(",", ""))
    except ValueError:
        return None


def ts(s: str) -> str:
    return datetime.strptime(s, "%m.%d.%Y %H:%M").strftime("%Y-%m-%d %H:%M")


def parse_row(c: list[str]) -> dict | None:
    # [tag cell], open_server, open_user, close_server, close_user, symbol, side, [lots],
    # open, close, pips, profit, duration  (server = "brokerTime" columns)
    while c and not DATE.fullmatch(c[0]) and len(c) > 11 and c[0] == "":
        c = c[1:]
    if len(c) < 11 or not DATE.fullmatch(c[0]) or not DATE.fullmatch(c[2]):
        return None
    # anchor on the duration cell: ... open, close, pips, profit, duration
    d = next((i for i in range(9, len(c)) if c[i] and DURATION.fullmatch(c[i].replace(" ", ""))), None)
    if d is None:
        return None
    # cells between side and duration; MyFxBook uses four layouts
    layouts = {3: ["open", "close", "pips"],                               # lots + profit hidden
               4: ["open", "close", "pips", "profit"],
               5: ["lots", "open", "close", "pips", "profit"],
               6: ["lots", "sl", "tp", "open", "close", "pips"],          # profit hidden
               7: ["lots", "sl", "tp", "open", "close", "pips", "profit"]}
    vals = c[6:d]
    names = layouts.get(len(vals))
    if not names:
        return None
    # SL/TP cells read "price pips money" or "-": keep the price
    first = lambda s: num(s.split()[0]) if s and s.split() and s.split()[0] not in ("-",) else ""
    v = {n: (first(x) if n in ("sl", "tp") else num(x)) for n, x in zip(names, vals)}
    return dict(open_server=ts(c[0]), close_server=ts(c[2]), symbol=c[4], side=c[5],
                lots=v.get("lots", ""), sl=v.get("sl", ""), tp=v.get("tp", ""),
                open_price=v["open"], close_price=v["close"], pips=v["pips"],
                profit=v.get("profit", ""), duration=c[d])


def trades(src: Path) -> list[dict]:
    seen, out = set(), []
    pages = sorted(glob.glob(str(src / "hist" / "*.html")))
    first = src / "hist1.json"
    texts = [Path(p).read_text(errors="ignore") for p in pages]
    if first.exists():
        try:
            texts.append(json.loads(first.read_text())["content"]["history"])
        except (KeyError, ValueError, TypeError):
            pass
    for t in texts:
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
            row = parse_row(cells(r))
            if not row:
                continue
            key = tuple(row.values())
            if key not in seen:
                seen.add(key)
                out.append(row)
    return sorted(out, key=lambda r: r["open_server"])


def info(src: Path) -> str:
    parts = []
    for name in ("general.json", "stats.json"):
        p = src / name
        if not p.exists():
            continue
        try:
            content = json.loads(p.read_text()).get("content", {})
        except ValueError:
            continue
        for v in (content.values() if isinstance(content, dict) else [content]):
            text = html.unescape(re.sub(r"<[^>]+>", "\n", str(v)))
            lines = [l.strip() for l in text.splitlines() if l.strip()]
            parts.append("\n".join(lines))
    return "\n\n".join(parts)


def main():
    src_root, dst_root = Path(sys.argv[1]), Path(sys.argv[2])
    for src in sorted(p for p in src_root.iterdir() if p.is_dir()):
        dst = dst_root / src.name
        dst.mkdir(parents=True, exist_ok=True)
        rows = trades(src)
        if rows:
            with open(dst / "trades.csv", "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
        (dst / "info.md").write_text(f"# {src.name}: vendor page (MyFxBook)\n\n```\n{info(src)}\n```\n")
        span = f"{rows[0]['open_server'][:10]} -> {rows[-1]['open_server'][:10]}" if rows else "no trade history"
        syms = sorted({r['symbol'] for r in rows})
        print(f"{src.name:14s} {len(rows):5d} trades  {span}  {','.join(syms)[:70]}")


if __name__ == "__main__":
    main()
