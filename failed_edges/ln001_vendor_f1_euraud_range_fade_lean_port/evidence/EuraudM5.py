from AlgorithmImports import *
from QuantConnect.Data import SubscriptionDataSource
from QuantConnect.Python import PythonData
from datetime import datetime, time, timedelta


class EuraudM5Bar(PythonData):
    """EURAUD M5 bar from a local CSV (server time = UTC+2)."""

    def GetSource(self, config, date, is_live_mode):
        return SubscriptionDataSource(
            "/Lean/Data/custom/euraud/m5.csv",
            SubscriptionTransportMedium.LocalFile,
        )

    def Reader(self, config, line, date, is_live_mode):
        if not line or line[0] == ",":
            return None
        p = line.split(",")
        if len(p) < 5:
            return None
        bar = EuraudM5Bar()
        bar.Symbol = config.Symbol
        bar.Time = datetime.strptime(p[0], "%Y%m%d %H:%M")
        bar.EndTime = bar.Time + timedelta(minutes=5)
        bar.Open = float(p[1])
        bar.High = float(p[2])
        bar.Low = float(p[3])
        bar.Close = float(p[4])
        bar.Value = bar.Close
        return bar


class EuraudSessionFade(QCAlgorithm):
    """Port of the Vendor-F1-EURAUD reconstruction to LEAN.

    Fade the top/bottom 30% of the prior session range at 22:55-23:59
    server time, TP 4 pips, SL 45 pips, flat by 04:00.
    """

    START = time(22, 55)
    LAST_ENTRY = time(23, 59)
    FLAT_BY = time(4, 0)
    FADE_ZONE = 0.30
    TP = 4.0 * 0.0001
    SL = 45.0 * 0.0001
    RISK_LOTS_PER_100 = 0.02
    MAX_LOTS = 10.0

    def Initialize(self):
        self.SetStartDate(2025, 1, 1)
        self.SetEndDate(2026, 10, 30)
        self.SetAccountCurrency("AUD")
        self.SetCash(10000)
        self.SetTimeZone(TimeZones.Utc)

        props = SymbolProperties("EUR/AUD", "AUD", 1, 0.00001, 1, "EURAUD")
        hours = SecurityExchangeHours.AlwaysOpen(TimeZones.Utc)
        sec = self.AddData(EuraudM5Bar, "EURAUD", props, hours, Resolution.Minute)
        self.symbol = sec.Symbol
        sec.SetLeverage(100)
        sec.SetFeeModel(ConstantFeeModel(3.5, "AUD"))
        sec.SetSlippageModel(ConstantSlippageModel(0.00006))

        self.day = None
        self.hi = None
        self.lo = None
        self.traded_day = None
        self.flat_day = None

        self.side = 0
        self.qty = 0
        self.entry = 0.0
        self.sl = 0.0
        self.tp = 0.0

    def _close(self, price, reason):
        self.MarketOrder(self.symbol, -self.side * self.qty)
        self.Log(f"CLOSE {reason} {price:.5f} pnl={(price-self.entry)*self.side*self.qty:.2f}")
        self.side = 0
        self.qty = 0

    def OnData(self, slice):
        if self.symbol not in slice:
            return
        bar = slice[self.symbol]
        now = self.Time

        if self.day != now.date():
            self.day = now.date()
            self.hi = None
            self.lo = None

        # open position management
        if self.side != 0:
            if self.side > 0:
                if bar.Low <= self.sl:
                    self._close(self.sl, "sl")
                elif bar.High >= self.tp:
                    self._close(self.tp, "tp")
            else:
                if bar.High >= self.sl:
                    self._close(self.sl, "sl")
                elif bar.Low <= self.tp:
                    self._close(self.tp, "tp")

            if self.side != 0 and self.FLAT_BY <= now.time() < self.START and self.flat_day != now.date():
                self._close(bar.Close, "time")
                self.flat_day = now.date()

        # prior-session range
        if now.time() < self.START:
            self.hi = bar.High if self.hi is None else max(self.hi, bar.High)
            self.lo = bar.Low if self.lo is None else min(self.lo, bar.Low)

        if self.side != 0 or self.traded_day == now.date():
            return
        if not (self.START <= now.time() <= self.LAST_ENTRY):
            return
        if self.hi is None or self.hi <= self.lo:
            return

        pos = (bar.Close - self.lo) / (self.hi - self.lo)
        if pos <= self.FADE_ZONE:
            side = 1
        elif pos >= 1 - self.FADE_ZONE:
            side = -1
        else:
            return

        equity = self.Portfolio.TotalPortfolioValue
        lots = min(self.MAX_LOTS, max(0.01, round(equity / 100 * self.RISK_LOTS_PER_100, 2)))
        self.qty = int(lots * 100000)
        self.side = side
        self.entry = bar.Close
        self.sl = bar.Close - side * self.SL
        self.tp = bar.Close + side * self.TP
        self.traded_day = now.date()
        self.MarketOrder(self.symbol, side * self.qty)
        self.Log(f"OPEN {side} {self.qty} {bar.Close:.5f} sl={self.sl:.5f} tp={self.tp:.5f} range={(self.hi-self.lo)/0.0001:.1f}p")


if __name__ == "__main__":
    pass
