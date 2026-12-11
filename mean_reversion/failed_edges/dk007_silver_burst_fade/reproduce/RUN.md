# reruns/duka_burst_stored: gold burst v2 (duka #12) and silver burst fade (duka #14)

| Date (UTC) | Command | Input sha256 | Wall |
|---|---|---|---|
| 2026-11-12 ~12:55 | `PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/failed-edges/.venv/bin/python stored_tables.py` | `~/duka/gold_v2.out` d62fcf9262090eb33af9784c5de86c0c2025a03c3855f303e5d723b183203b05; `~/duka/silver.out` 2af4469d9586ab7eaa67d8f4e517b73845ca322c1ddc352f54354f271b7b3571 | < 10 s |

NO RERUN POSSIBLE: the Octa tick exports (`~/.mt5wine/drive_c/Program Files/Octa Markets MetaTrader 5/MQL5/Files/{gold_bin,xag_bin}`) no longer exist on the research server (checked 2026-11-12; the whole Octa terminal directory is gone). All numbers are copied from the two stored outputs; the battery is reduced to what yearly P&L supports.
