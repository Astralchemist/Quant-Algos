/*
 * Weekly ATR-z mean reversion, LEAN port.
 * Rule source (copied, not re-tuned):
 *   code/mr_engine.py:26        CFG = (168, 2.5, 0.1, 3.5, 36)  SMA/STD len, entry z, exit z, stop ATR, max bars
 *   code/scan.py:249-256        candidates: z = (c[k-1]-SMA_L[k-1])/STD_L[k-1] (windows end at k-2: scan.py:74-77),
 *                               |z| >= zth, side = -sign(z), entry at the open of bar k, minute % 60 == 0, k >= max(L,20)
 *   code/scan.py:171-214        simulate_z: one position per symbol; stop = entry -/+ 3.5*ATR14[k] checked from bar k
 *                               (gap at open -> open); exit at bar close when z[j] >= +exit_z (long) / <= -exit_z (short)
 *                               for j > k; time exit at close of bar k+36; swap per night, x3 after a Wednesday bar
 *   holdout_mp/mp_eval.py:89-95 V2 gate: ATR14[k-1]/close[k-1] >= 0.0012 and |z[k-1]| <= 3.2
 *   holdout_mp/PREREGISTERED_weekly_mr_multipair.md: universe (16 pairs), V1/V2, 2007-2025
 *   candidate.md: 3 seen pairs GBPCAD, EURCAD, AUDCAD
 * Note: the prereg text says "exit when |z| <= 0.1"; the code (scan.py:199) exits when z crosses to +0.1 (long) /
 *   -0.1 (short). The code is what produced every number, so the code rule is ported.
 * LEAN differences by construction: entry fills at the close of the signal bar (bid/ask), not the next open;
 *   a triggered stop fills at min(stop, bar close) (FillModel.cs:378), not at the stop.
 * Parameters (GetParameter): L, zth, exitz, stop-atr, hold, atrpct-min (0 = off), zmax (0 = off),
 *   dir (fade|follow; follow exits when z returns to within exitz of the mean), plus FeBase parameters.
 */
using System;

namespace FailedEdges
{
    public class MrWeekly : FeBase
    {
        private int _l, _hold;
        private double _zth, _exitz, _stopAtr, _atrPctMin, _zmax;
        private bool _follow;
        protected override string DefaultPairs => "GBPCAD,EURCAD,AUDCAD";
        protected override string DefaultSwap => "source";

        protected override void Setup()
        {
            _l = ParI("L", 168); _zth = ParD("zth", 2.5); _exitz = ParD("exitz", 0.1); _stopAtr = ParD("stop-atr", 3.5);
            _hold = ParI("hold", 36); _atrPctMin = ParD("atrpct-min", 0); _zmax = ParD("zmax", 0);
            _follow = Par("dir", "fade") == "follow";
            Log($"MrWeekly L={_l} zth={_zth} exitz={_exitz} stop={_stopAtr} hold={_hold} atrpct={_atrPctMin} zmax={_zmax} follow={_follow}");
        }

        /// z[m] = (c[m] - mean(c[m-L..m-1])) / std(c[m-L..m-1], ddof 1)   (mr_engine.zscore, scan.prep_rolls)
        private double Z(Pair p, int m)
        {
            if (m < _l) return double.NaN;
            var mu = Mean(p.C, m - _l, m);
            var sd = Math.Max(Std1(p.C, m - _l, m, mu), 1e-12);
            return (p.C[m] - mu) / sd;
        }

        protected override void OnBar(Pair p, int m)
        {
            var z = Z(p, m);
            var t = p.Open;
            if (t != null && !t.ExitPending)
            {
                var k = t.EntryBar;
                var zexit = !_follow
                    ? (t.Side > 0 && z >= _exitz) || (t.Side < 0 && z <= -_exitz)
                    : (t.Side > 0 && z <= _exitz) || (t.Side < 0 && z >= -_exitz);
                if (m > k && !double.IsNaN(z) && zexit) ExitMarket(p, m, "zexit");
                else if (m >= k + _hold) ExitMarket(p, m, "time");
            }
            if (p.Open != null || double.IsNaN(z) || Math.Abs(z) < _zth) return;
            if (m + 1 < Math.Max(_l, 20) || p.NextOff(m)) return;
            var ns = p.NextStart(m);
            if (ns < TradeStart || ns >= TradeEnd) return;
            if (_atrPctMin > 0 && !(p.Atr(m) / p.C[m] >= _atrPctMin)) return;
            if (_zmax > 0 && Math.Abs(z) > _zmax) return;
            var side = z > 0 ? -1 : 1;
            if (_follow) side = -side;
            var d = _stopAtr * p.Atr(m + 1);
            Enter(p, m, side, d, f => Tuple.Create(f - side * d, double.NaN), "mr");
        }
    }
}
