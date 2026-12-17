/*
 * failed-edges / LEAN replay: shared plumbing for every ported strategy.
 *
 * Data: LEAN native forex quote bars written by tools/convert.py (bid = mid - s/2, ask = mid + s/2, s = the
 *       per-bar spread the protocol "data" cost mode uses). Bar timestamps are IC server time (NY+7) and the
 *       algorithm runs in UTC, so Time.Hour == server hour, as in the source scripts.
 * Rolling arrays: mid OHLC rebuilt from (bid+ask)/2, which equals the source npz o/h/l/c (6-decimal rounding).
 * Costs:  bid/ask fills (LEAN forex fill model), commission $3.5 per side per 100k base units ($7/lot round trip,
 *         a PRIOR), optional pip slippage (stress mode), swap credited/debited to the cashbook at every server
 *         day change while a trade is open, x3 when the night follows a Wednesday bar (scan.py:157-160).
 * Sizing: units = risk * equity / (risk distance in price * quote->USD rate); R per trade = net USD / risk USD.
 * Trade log: trades.csv in the working directory (one row per closed trade, with R).
 */
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using QuantConnect;
using QuantConnect.Algorithm;
using QuantConnect.Data;
using QuantConnect.Data.Market;
using QuantConnect.Orders;
using QuantConnect.Orders.Fees;
using QuantConnect.Orders.Fills;
using QuantConnect.Orders.Slippage;
using QuantConnect.Securities;

namespace FailedEdges
{
    public class UsdPerLotFee : FeeModel
    {
        private readonly decimal _perSide;
        public UsdPerLotFee(decimal perSide) { _perSide = perSide; }
        public override OrderFee GetOrderFee(OrderFeeParameters parameters)
        {
            return new OrderFee(new CashAmount(_perSide * parameters.Order.AbsoluteQuantity / 100000m, "USD"));
        }
    }

    public class PipSlippage : ISlippageModel
    {
        private readonly decimal _px;
        public PipSlippage(decimal px) { _px = px; }
        public decimal GetSlippageApproximation(Security asset, Order order) { return _px; }
    }

    /// stopfill=price: a triggered stop fills at the stop, or at the bar open when the bar opens through it
    /// (the source simulators' rule), instead of LEAN's default min(stop, bar close) (FillModel.cs:374-391).
    public class StopAtPriceFillModel : ImmediateFillModel
    {
        public override OrderEvent StopMarketFill(Security asset, StopMarketOrder order)
        {
            var fill = base.StopMarketFill(asset, order);
            if (fill.Status != OrderStatus.Filled) return fill;
            var prices = GetPricesCheckingPythonWrapper(asset, order.Direction);
            var slip = asset.SlippageModel.GetSlippageApproximation(asset, order);
            fill.FillPrice = order.Direction == OrderDirection.Sell
                ? Math.Min(order.StopPrice, prices.Open) - slip
                : Math.Max(order.StopPrice, prices.Open) + slip;
            return fill;
        }
    }

    public class Pair
    {
        public string Name;
        public Symbol Symbol;
        public Security Sec;
        public double Pip, CommPips, SwapL, SwapS;
        public readonly List<DateTime> T = new List<DateTime>();
        public readonly List<double> O = new List<double>(), H = new List<double>(), L = new List<double>(),
            C = new List<double>(), TR = new List<double>(), Spread = new List<double>();
        public readonly Dictionary<DateTime, Tuple<DateTime, bool>> NextExc = new Dictionary<DateTime, Tuple<DateTime, bool>>();
        public Trade Open;
        public int N => C.Count;
        public object State;                       // strategy-specific per-pair state

        /// start time of the bar after bar m (scan.py tests the entry bar's own timestamp)
        public DateTime NextStart(int m)
        {
            return NextExc.TryGetValue(T[m], out var e) ? e.Item1 : T[m].AddHours(1);
        }
        /// true when the bar after m does not start on the hour (scan.py: minute % 60 == 0 entry rule)
        public bool NextOff(int m)
        {
            return NextExc.TryGetValue(T[m], out var e) && e.Item2;
        }
        /// ATR14 as in scan.load (code/scan.py:49-51) and ict.atr14: mean true range of bars i-14..i-1
        public double Atr(int i)
        {
            if (i < 15) return double.NaN;
            double s = 0;
            for (var q = i - 14; q < i; q++) s += TR[q];
            return s / 14.0;
        }
    }

    public class Trade
    {
        public Pair P;
        public int Side, EntryBar, ExitBar, Nights;
        public DateTime DecisionTime, ExitTime;
        public decimal Qty, EntryFill, ExitFill;
        public double RiskPx, RiskUsd, SwapUsd, SwapQuote, StopPx, TgtPx;
        public List<OrderTicket> Exits = new List<OrderTicket>();
        public bool ExitPending;
        public string Reason = "", Tag = "";
    }

    public abstract class FeBase : QCAlgorithm
    {
        protected readonly Dictionary<string, Pair> Pairs = new Dictionary<string, Pair>();
        protected List<string> Names;
        protected double Risk, SlipPips;
        protected decimal CommSide;
        protected string SwapMode, StopFill;
        protected bool Sweep;
        protected DateTime TradeStart, TradeEnd;
        private StreamWriter _tl;
        private readonly Dictionary<int, Trade> _byOrder = new Dictionary<int, Trade>();
        protected int Skipped;
        protected static readonly CultureInfo Inv = CultureInfo.InvariantCulture;

        protected virtual string DefaultPairs => "EURUSD";
        protected virtual string DefaultSwap => "off";
        protected abstract void Setup();
        protected abstract void OnBar(Pair p, int m);

        protected string Par(string k, string d) => GetParameter(k, d);
        protected double ParD(string k, double d) => double.Parse(GetParameter(k, d.ToString(Inv)), Inv);
        protected int ParI(string k, int d) => int.Parse(GetParameter(k, d.ToString(Inv)), Inv);

        public override void Initialize()
        {
            SetTimeZone(TimeZones.Utc);
            SetStartDate(DateTime.ParseExact(Par("start", "2006-01-01"), "yyyy-MM-dd", Inv));
            SetEndDate(DateTime.ParseExact(Par("end", "2025-12-31"), "yyyy-MM-dd", Inv));
            SetCash(ParD("cash", 100000));
            TradeStart = DateTime.ParseExact(Par("trade-start", "2007-01-01"), "yyyy-MM-dd", Inv);
            TradeEnd = DateTime.ParseExact(Par("trade-end", "2026-01-01"), "yyyy-MM-dd", Inv);
            Risk = ParD("risk", 0.002);
            SlipPips = ParD("slip-pips", 0);
            SwapMode = Par("swap", DefaultSwap);
            StopFill = Par("stopfill", "lean");
            Sweep = Par("sweep", "1") == "1";
            CommSide = (decimal)ParD("comm-usd-side", 3.5);
            var meta = Par("meta-dir", "~/failed-edges/lean/data/meta");
            Names = Par("pairs", DefaultPairs).Split(',').Select(s => s.Trim()).Where(s => s.Length > 0).ToList();
            foreach (var n in Names)
            {
                var sec = AddForex(n, Resolution.Hour, Market.Oanda, fillForward: false, leverage: 100m);
                var p = new Pair { Name = n, Symbol = sec.Symbol, Sec = sec };
                var row = File.ReadAllLines(Path.Combine(meta, n + ".csv"))[1].Split(',');
                p.Pip = double.Parse(row[0], Inv); p.CommPips = double.Parse(row[1], Inv);
                p.SwapL = double.Parse(row[2], Inv); p.SwapS = double.Parse(row[3], Inv);
                foreach (var l in File.ReadAllLines(Path.Combine(meta, n + "_next.csv")).Skip(1))
                {
                    var f = l.Split(',');
                    p.NextExc[DateTime.ParseExact(f[0], "yyyy-MM-dd HH:mm", Inv)] =
                        Tuple.Create(DateTime.ParseExact(f[1], "yyyy-MM-dd HH:mm", Inv), f[2] == "1");
                }
                sec.SetFeeModel(new UsdPerLotFee(CommSide));
                sec.SetSlippageModel(new PipSlippage((decimal)(SlipPips * p.Pip)));
                if (StopFill == "price") sec.SetFillModel(new StopAtPriceFillModel());
                Pairs[n] = p;
            }
            _tl = new StreamWriter(Par("trades-out", "trades.csv"));
            _tl.WriteLine("sym,side,decision_time,entry_bar_time,exit_time,entry_fill,exit_fill,qty,risk_px,risk_usd," +
                          "gross_usd,fees_usd,swap_usd,nights,net_usd,R,reason,tag");
            Setup();
            Log($"FE params: pairs={string.Join("|", Names)} risk={Risk} slip={SlipPips} swap={SwapMode} comm={CommSide} stopfill={StopFill} sweep={Sweep} " +
                $"trade-start={TradeStart:yyyy-MM-dd} trade-end={TradeEnd:yyyy-MM-dd}");
        }

        public override void OnData(Slice slice)
        {
            foreach (var n in Names)
            {
                var p = Pairs[n];
                if (!slice.QuoteBars.TryGetValue(p.Symbol, out var q) || q.Bid == null || q.Ask == null) continue;
                double o = (double)(q.Bid.Open + q.Ask.Open) / 2, h = (double)(q.Bid.High + q.Ask.High) / 2,
                    l = (double)(q.Bid.Low + q.Ask.Low) / 2, c = (double)(q.Bid.Close + q.Ask.Close) / 2;
                var m = p.N;
                p.T.Add(q.Time); p.O.Add(o); p.H.Add(h); p.L.Add(l); p.C.Add(c);
                p.Spread.Add((double)(q.Ask.Close - q.Bid.Close));
                p.TR.Add(m == 0 ? double.NaN : Math.Max(h - l, Math.Max(Math.Abs(h - p.C[m - 1]), Math.Abs(l - p.C[m - 1]))));
                var tr = p.Open;
                if (tr != null && tr.EntryBar < m && p.T[m].Date != p.T[m - 1].Date) ApplySwap(tr, m);
                if (tr != null && tr.ExitPending) Finish(tr, m);
                OnBar(p, m);
            }
        }

        /// MT5-sign swap in pips per night: positive = credit. "source": own side; "worst": the worse side as a
        /// cost, credits ignored (continuation.py:39); "off": none.
        private double SwapPips(Trade t)
        {
            switch (SwapMode)
            {
                case "source": return t.Side > 0 ? t.P.SwapL : t.P.SwapS;
                case "worst": return -Math.Max(Math.Max(-t.P.SwapL, -t.P.SwapS), 0.0);
                default: return 0.0;
            }
        }

        private void ApplySwap(Trade t, int m)
        {
            var nights = t.P.T[m - 1].DayOfWeek == DayOfWeek.Wednesday ? 3 : 1;
            t.Nights += nights;
            var amt = SwapPips(t) * t.P.Pip * (double)t.Qty * nights;          // quote currency
            if (amt == 0) return;
            Portfolio.CashBook[t.P.Sec.QuoteCurrency.Symbol].AddAmount((decimal)amt);
            t.SwapQuote += amt;
            t.SwapUsd += amt * (double)t.P.Sec.QuoteCurrency.ConversionRate;
        }

        /// Market entry at the close of bar m (LEAN fills market orders on the latest quote: ask for buys, bid for
        /// sells). levels(fill) returns (stop, target); target NaN = stop only. riskPx sizes the trade.
        protected Trade Enter(Pair p, int m, int side, double riskPx, Func<double, Tuple<double, double>> levels, string tag)
        {
            var conv = (double)p.Sec.QuoteCurrency.ConversionRate;
            if (riskPx <= 0 || double.IsNaN(riskPx) || conv <= 0) { Skipped++; return null; }
            var riskUsd = Risk * (double)Portfolio.TotalPortfolioValue;
            var qty = Math.Floor(riskUsd / (riskPx * conv));
            if (qty < 1) { Skipped++; return null; }
            var t = new Trade { P = p, Side = side, EntryBar = m + 1, DecisionTime = Time, Qty = (decimal)qty,
                RiskPx = riskPx, RiskUsd = riskUsd, Tag = tag };
            var ticket = MarketOrder(p.Symbol, side * (decimal)qty, tag: "entry " + tag);
            if (ticket.Status != OrderStatus.Filled) { Skipped++; Log($"entry not filled {p.Name} {ticket.Status}"); return null; }
            t.EntryFill = ticket.AverageFillPrice;
            var lv = levels((double)t.EntryFill);
            t.StopPx = lv.Item1; t.TgtPx = lv.Item2;
            var exitQty = -side * (decimal)qty;
            List<OrderTicket> tickets;
            if (double.IsNaN(t.TgtPx))
                tickets = new List<OrderTicket> { StopMarketOrder(p.Symbol, exitQty, (decimal)t.StopPx, tag: "stop") };
            else
                tickets = OneCancelsOtherOrder(new[]
                {
                    OrderFactory.StopMarketOrder(p.Symbol, exitQty, (decimal)t.StopPx, tag: "stop"),
                    OrderFactory.LimitOrder(p.Symbol, exitQty, (decimal)t.TgtPx, tag: "target")
                });
            foreach (var tk in tickets) { t.Exits.Add(tk); _byOrder[tk.OrderId] = t; }
            p.Open = t;
            return t;
        }

        protected void ExitMarket(Pair p, int m, string reason)
        {
            var t = p.Open;
            if (t == null || t.ExitPending) return;
            foreach (var tk in t.Exits) if (tk.Status.IsOpen()) tk.Cancel("exit " + reason);
            var ticket = MarketOrder(p.Symbol, -t.Side * t.Qty, tag: reason);
            t.ExitFill = ticket.AverageFillPrice; t.ExitTime = Time; t.Reason = reason;
            Finish(t, m);
        }

        public override void OnOrderEvent(OrderEvent e)
        {
            if (e.Status != OrderStatus.Filled) return;
            if (!_byOrder.TryGetValue(e.OrderId, out var t) || t.ExitPending || t.P.Open != t) return;
            t.ExitPending = true; t.ExitFill = e.FillPrice; t.ExitTime = e.UtcTime;
            t.Reason = Transactions.GetOrderById(e.OrderId).Tag;
        }

        private void Finish(Trade t, int m)
        {
            t.ExitBar = m;
            var gross = (double)t.P.Sec.Holdings.LastTradeProfit;
            var fees = 2.0 * (double)CommSide * (double)t.Qty / 100000.0;
            var net = gross - fees + t.SwapUsd;
            // P&L sweep (sweep=1, default): an MT5 account books closed P&L in the account currency. LEAN leaves it in
            // the quote currency and revalues it forever, which made the multi-pair books drift (see README). Convert
            // this trade's realised quote-currency P&L and swap to USD at the current rate.
            var q = t.P.Sec.QuoteCurrency;
            if (Sweep && q.Symbol != AccountCurrency)
            {
                var amtQ = (t.ExitFill - t.EntryFill) * t.Side * t.Qty + (decimal)t.SwapQuote;
                q.AddAmount(-amtQ);
                Portfolio.CashBook[AccountCurrency].AddAmount(amtQ * q.ConversionRate);
            }
            _tl.WriteLine(string.Join(",", t.P.Name, t.Side, t.DecisionTime.ToString("yyyy-MM-dd HH:mm", Inv),
                t.P.NextStart(t.EntryBar - 1).ToString("yyyy-MM-dd HH:mm", Inv), t.ExitTime.ToString("yyyy-MM-dd HH:mm", Inv),
                t.EntryFill.ToString(Inv), t.ExitFill.ToString(Inv), t.Qty.ToString(Inv), t.RiskPx.ToString("R", Inv),
                t.RiskUsd.ToString("F2", Inv), gross.ToString("F2", Inv), fees.ToString("F2", Inv), t.SwapUsd.ToString("F2", Inv),
                t.Nights, net.ToString("F2", Inv), (net / t.RiskUsd).ToString("F5", Inv), t.Reason, t.Tag));
            foreach (var tk in t.Exits) _byOrder.Remove(tk.OrderId);
            t.P.Open = null;
        }

        public override void OnEndOfAlgorithm()
        {
            var open = Pairs.Values.Count(p => p.Open != null);
            Log($"FE end: open trades not logged {open}, skipped entries {Skipped}");
            _tl.Flush(); _tl.Close();
        }

        // ---------- helpers shared by strategies ----------
        protected static double Mean(List<double> x, int a, int b) { double s = 0; for (var i = a; i < b; i++) s += x[i]; return s / (b - a); }
        protected static double Std1(List<double> x, int a, int b, double mu)
        {
            double s = 0; for (var i = a; i < b; i++) { var d = x[i] - mu; s += d * d; }
            return Math.Sqrt(s / (b - a - 1));
        }
        protected static double Max(List<double> x, int a, int b) { var v = double.MinValue; for (var i = a; i < b; i++) v = Math.Max(v, x[i]); return v; }
        protected static double Min(List<double> x, int a, int b) { var v = double.MaxValue; for (var i = a; i < b; i++) v = Math.Min(v, x[i]); return v; }
    }
}
