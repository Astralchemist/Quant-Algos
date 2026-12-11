# LEAN install on the research server (2026-11-12)

Outcome: **option (a) worked**. LEAN was built from source with a user-local .NET SDK. No sudo, no password and no Docker
were used. The Docker binary is still at `/usr/bin/docker` from the earlier install, but no image was pulled.

## Host
- Ubuntu 26.04.1 LTS, kernel 7.0.0-42-generic, 6 cores, 11.4 GiB RAM.
- Python used for data and our simulators: system python3, numpy 2.3.5, pandas 3.1.0, numba 0.68.1.

## Steps (in order)
1. `git clone --depth 1 https://github.com/QuantConnect/Lean` into `~/lean-engine/Lean`.
   - Commit `2d3a3d2436ce99be531f932fc452f63504a2331f` (2026-11-12 03:54 UTC, "Fall back to the original key when a mapped DataFrame key is invalid for the index (#10088)").
   - The repo targets `net10.0` (`Launcher/*.csproj`, `Common/*.csproj`).
   - The clone first went to `~/failed-edges/lean/src` and was moved out of the repo before the build.
2. `curl -sSL https://dot.net/v1/dotnet-install.sh -o ~/lean-engine/dotnet-install.sh`
   - sha256 `082f7685e156738a1b2e2ed8381a621870d4ce8e8c59278034556f05c186eb2e`.
   - Then `nice -n 10 bash dotnet-install.sh --channel 10.0 --install-dir ~/.dotnet`.
   - Installed SDK 10.0.404 (commit 2ab2854867) and runtimes Microsoft.NETCore.App / AspNetCore.App 10.0.15.
   - `~/.dotnet` already held an unrelated `corefx/` folder from 2026-10-30; it was left untouched.
3. Build:
   ```
   DOTNET_ROOT=~/.dotnet taskset -c 3-5 nice -n 10 dotnet build -c Release -m:3 Launcher/QuantConnect.Lean.Launcher.csproj
   ```
   - Exit 0, 0 errors, 4455 warnings, 1:51 wall, max RSS 316 MB.
   - Log: `~/lean-engine/build.log`.
4. Strategy library:
   ```
   cd ~/failed-edges/lean/build && dotnet build -c Release -m:3
   ```
   - Builds `FailedEdges.csproj` against the LEAN DLLs into `build/bin/FailedEdges.dll`.
   - References: QuantConnect.Common, QuantConnect.Algorithm, QuantConnect.Indicators, NodaTime, Python.Runtime. Python.Runtime is required at compile time even for C#.
5. Data, written by `tools/convert.py` (read-only on algo-scan):
   - Output: `data/{obs,zero,x2}/forex/oanda/hour/*.zip`, plus `data/meta/`.
   - `symbol-properties` is a symlink to the clone's `Data/symbol-properties`.
   - `market-hours` is a copy of the clone's database with every `Forex-oanda-*` exchange and data time zone set to UTC. Bars carry IC server time, and LEAN would otherwise shift `Time` into New York time.
   - `alternative/interest-rate/usa` is a symlink to the clone's file, which LEAN uses as the Sharpe risk-free rate.

## Running
`tools/run_lean.sh <dir> <AlgoClass> <obs|zero|x2> <core> key=value...`:
- Writes a launcher config with `tools/mkconfig.py`, starting from the clone's `Launcher/config.json`.
- Overrides: `force-exchange-always-open: true`, `algorithm-language: CSharp`, `algorithm-location: build/bin/FailedEdges.dll`, results folder = `<dir>`.
- Runs `taskset -c <core> nice -n 10 dotnet QuantConnect.Lean.Launcher.dll`, with `DOTNET_GCHeapHardLimit` = 1.5 GB.

`tools/batch.py` holds a `flock` on `.cores/{3,4,5}.lock`, so at most 3 LEAN processes run at once, each pinned to one of cores 3-5. Our simulator runs are pinned to cores 3-5 as well.

Live services (`systemctl --user`: kalshi2-rec3, kalshi2-xsec, mt5-forward, xvfb) were checked during the runs: all `active`.

## Known engine messages (harmless here)
- `LocalDiskMapFileProvider ... equity/usa/map_files does not exist`: no equities are used.
- `failed-data-requests-*.txt`: LEAN default requests for data that is not on disk.
- On 19-pair runs with about 150k orders, the final result message can raise `OutOfMemoryException` at the 1.5 GB heap cap, in `Extensions.GetHash(orders)`.
  - LEAN has already written `*-summary.json` with the full statistics block by then.
  - `run_lean.sh` therefore takes STATISTICS from that file, and falls back to the `STATISTICS::` log lines.
  - The cap was kept to protect the live services.

## Disk (du, after the runs)
| Path | Size |
|---|---|
| `~/lean-engine` (clone + build + installer) | 928 MB |
| `~/.dotnet` (SDK 10.0.404, incl. the pre-existing `corefx/`) | 629 MB |
| `~/.nuget` (package cache, created by the build) | 581 MB |
| `~/failed-edges/lean/data` | 154 MB |
| `~/failed-edges/lean` total | see README "Disk" |

New disk use is well under the 20 GB limit. Free space before the work was 42 GB (`df /`), and 39 GB after the install.

## Uninstall
`rm -rf ~/lean-engine ~/.nuget ~/failed-edges/lean/data`, plus `~/.dotnet/{sdk,shared,host,packs,templates,dotnet,...}`. Keep `~/.dotnet/corefx`.
