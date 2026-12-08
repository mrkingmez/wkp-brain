"""Variant C extra brakes, one instance per paper book. They can only stop NEW trades, never close one.
  drawdown: equity down X percent from the book's peak halts new trades until a person deletes the marker (replay: never).
  losing days: N losing days in a row (realized) pauses new trades for M trading days. A day with no closed trade does not
               reset the run (conservative reading), a day with realized net zero or better does.
  STOP file: intervals during which new trades are halted."""


class Brakes:
    def __init__(self, cfg, start_equity, stop_intervals=(), cleared_at=()):
        B = cfg["brakes"]
        self.dd_pct, self.n_lose, self.n_pause = float(B["drawdown_halt_pct"]), int(B["losing_days"]), int(B["pause_trading_days"])
        self.peak = float(start_equity)
        self.halted = None              # date text when the drawdown halt fired
        self.halts = []                 # every date it fired
        self.pauses = []                # first day of each pause
        self.stop_intervals = list(stop_intervals)     # [(from datetime, to datetime or None)]
        self.cleared_at = sorted(cleared_at)           # datetimes when a person deleted the halt marker
        self.day = None
        self.day_net = None
        self.streak = 0
        self.to_pause = 0
        self.paused_today = False

    def new_day(self, day):
        if day == self.day:
            return
        if self.day is not None and self.day_net is not None:
            self.streak = self.streak + 1 if self.day_net < 0 else 0
            if self.streak >= self.n_lose:
                self.to_pause, self.streak = self.n_pause, 0
                self.pauses.append(day.isoformat())
        self.day, self.day_net = day, None
        self.paused_today = self.to_pause > 0
        if self.paused_today:
            self.to_pause -= 1

    def realized(self, net):
        self.day_net = (self.day_net or 0.0) + net

    def mark(self, now, equity):
        while self.cleared_at and now >= self.cleared_at[0]:
            self.cleared_at.pop(0)
            if self.halted:
                self.halted, self.peak = None, equity
        self.peak = max(self.peak, equity)
        if not self.halted and self.peak > 0 and round((self.peak - equity) / self.peak * 100.0, 9) >= self.dd_pct:
            self.halted = self.day.isoformat() if self.day else now.date().isoformat()
            self.halts.append(self.halted)

    def blocked(self, now):
        """Reason new trades are blocked, or None."""
        for a, b in self.stop_intervals:
            if now >= a and (b is None or now < b):
                return "STOP file"
        if self.halted:
            return "drawdown halt since " + self.halted
        if self.paused_today:
            return "losing-day pause"
        return None
