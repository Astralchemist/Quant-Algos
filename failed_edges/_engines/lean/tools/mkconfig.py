"""Write a LEAN launcher config for one run.
usage: mkconfig.py <out.json> <AlgoClass> <data-mode obs|zero|x2> <results-dir> [key=value ...]
key=value pairs become algorithm parameters (GetParameter). Base: the stock Launcher/config.json of the
built LEAN commit, comments stripped."""
import json, re, sys
SRC = "~/lean-engine/Lean/Launcher/config.json"


def strip(s):
    out, i, ins = [], 0, False
    while i < len(s):
        ch = s[i]
        if ins:
            out.append(ch)
            if ch == "\\":
                out.append(s[i + 1]); i += 2; continue
            if ch == '"':
                ins = False
        elif ch == '"':
            ins = True; out.append(ch)
        elif s.startswith("//", i):
            while i < len(s) and s[i] != "\n":
                i += 1
            continue
        elif s.startswith("/*", i):
            i = s.index("*/", i) + 2; continue
        else:
            out.append(ch)
        i += 1
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def main():
    out, algo, mode, res = sys.argv[1:5]
    cfg = json.loads(strip(open(SRC).read()))
    cfg.update({
        "environment": "backtesting",
        "algorithm-type-name": f"FailedEdges.{algo}",
        "algorithm-language": "CSharp",
        "algorithm-location": "~/failed-edges/lean/build/bin/FailedEdges.dll",
        "data-folder": f"~/failed-edges/lean/data/{mode}/",
        "results-destination-folder": res,
        "force-exchange-always-open": True,
        "close-automatically": True,
        "show-missing-data-logs": False,
        "parameters": dict(a.split("=", 1) for a in sys.argv[5:]),
    })
    json.dump(cfg, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
