/*
 * scan.py ATR-bracket families, LEAN port: time-of-day fade/follow ("fade"), session breakout ("brk") and
 * all-hours Donchian breakout ("brkall"). One class, the family chosen by the parameter "fam".
 * Rule source (copied):
 *   code/scan.py:221-230  fade: entry bar k with minute == eh*60 and dow <= 3 (Mon-Thu), k >= max(L,20);
 *                         mv = (c[k-1] - c[k-1-L]) / ATR14[k-1]; |mv| >= th and (mx <= 0 or |mv| <= mx);
 *                         side = -sign(mv) (direction 0 = fade) or sign(mv) (1 = follow)
 *   code/scan.py:231-241  brk: entry bar k with minute == hour*60 and dow <= 4; up = c[k-1] > HH_L[k-1] + buf*ATR[k-1],
 *                         dn = c[k-1] < LL_L[k-1] - buf*ATR[k-1] (HH/LL windows end at k-2, scan.py:74-75);
 *                         side = up ? 1 : -1, flipped when direction == 0
 *   code/scan.py:242-252  brkall: the same breakout test on every on-the-hour bar (no hour/dow filter)
 *   code/scan.py:81-168   simulate: one position per symbol; TP = entry + tp*ATR14[k], SL = entry - sl*ATR14[k];
 *                         SL before TP in the same bar; checks start at bar k; time exit at close of bar k+hold;
 *                         swap per night (x3 after Wednesday)
 *   code/scan.py:320-325  brkall exits: tp 3.0, sl 1.5, hold 168
 *   code/small_account.py:23  the fade candidate cfg (2, 3, 0.5, 2, 0, 2.5, 1.5, 72) on GBPCAD EURCAD AUDCAD EURAUD USDCAD
 *   REPORT.md:71-72       "at 02:00 server, fade the previous 3-hour move if it exceeded 0.5 ATR, TP 2.5 ATR,
 *                         SL 1.5-2.5 ATR, max hold 72 h"
 * Parameters: fam, hour (eh), L, th, mx, buf, dir (0 fade / 1 follow), tp, sl, hold, entry (market|limit:<atr>),
 *   session (all | asia | london | ny : extra filter on the entry hour, extension only).
 */
using System;

namespace FailedEdges
{
    public class ScanBracket : FeBase
    {
        private string _fam, _session;
        private int _hour, _l, _dir, _hold;
        private double _th, _mx, _buf, _tp, _sl;
        protected override string DefaultPairs => "GBPCAD,EURCAD,AUDCAD,EURAUD,USDCAD";
        protected override string DefaultSwap => "source";

        protected override void Setup()
        {
            _fam = Par("fam", "fade");
            _hour = ParI("hour", 2); _l = ParI("L", 3); _th = ParD("th", 0.5); _mx = ParD("mx", 2);
            _buf = ParD("buf", 0); _dir = ParI("dir", 0); _tp = ParD("tp", 2.5); _sl = ParD("sl", 1.5); _hold = ParI("hold", 72);
            if (_fam == "brkall") { _tp = ParD("tp", 3.0); _sl = ParD("sl", 1.5); _hold = ParI("hold", 168); }
            _session = Par("session", "all");
            Log($"ScanBracket fam={_fam} hour={_hour} L={_l} th={_th} mx={_mx} buf={_buf} dir={_dir} tp={_tp} sl={_sl} hold={_hold} session={_session}");
        }

        private bool InSession(int h)
        {
            switch (_session)
            {
                case "asia": return h < 8;
                case "london": return h >= 8 && h < 14;
                case "ny": return h >= 14 && h < 20;
                default: return true;
            }
        }

        protected override void OnBar(Pair p, int m)
        {
            var t = p.Open;
            if (t != null && !t.ExitPending && m >= t.EntryBar + _hold) ExitMarket(p, m, "time");
            if (p.Open != null) return;
            var k = m + 1;
            if (k < Math.Max(_l, 20) || p.NextOff(m)) return;
            var ns = p.NextStart(m);
            if (ns < TradeStart || ns >= TradeEnd || !InSession(ns.Hour)) return;
            var dow = ((int)ns.DayOfWeek + 6) % 7;                         // Monday = 0, as the npz dow field
            int side;
            if (_fam == "fade")
            {
                if (ns.Hour != _hour || dow > 3) return;
                var a = p.Atr(m);
                var mv = (p.C[m] - p.C[m - _l]) / a;
                if (!(Math.Abs(mv) >= _th) || !(_mx <= 0 || Math.Abs(mv) <= _mx)) return;
                side = _dir == 0 ? -Math.Sign(mv) : Math.Sign(mv);
            }
            else
            {
                if (_fam == "brk" && (ns.Hour != _hour || dow > 4)) return;
                if (m - _l < 0) return;
                var hh = Max(p.H, m - _l, m); var ll = Min(p.L, m - _l, m);
                var a = p.Atr(m);
                var up = p.C[m] > hh + _buf * a; var dn = p.C[m] < ll - _buf * a;
                if (!up && !dn) return;
                side = up ? 1 : -1;
                if (_dir == 0) side = -side;
            }
            if (side == 0) return;
            var atr = p.Atr(k);
            Enter(p, m, side, _sl * atr, f => Tuple.Create(f - side * _sl * atr, f + side * _tp * atr), _fam);
        }
    }
}
