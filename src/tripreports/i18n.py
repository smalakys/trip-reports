"""Locale-aware formatting: numbers, dates, durations, plurals and UI strings."""

from __future__ import annotations

import datetime as dt
import tomllib

from .theme import ASSETS

NBSP = " "
NNBSP = " "
EN_DASH = "–"


class Locale:
    """UI strings and number, date and plural formats of one language (``assets/locales/<code>.toml``)."""

    def __init__(self, code: str):
        """Load the locale file of ``code``; raise ValueError for a language without one."""
        path = ASSETS / "locales" / f"{code}.toml"
        if not path.exists():
            raise ValueError(f"unsupported language {code!r}; add assets/locales/{code}.toml")
        self.data = tomllib.loads(path.read_text(encoding="utf-8"))
        self.code = code

    # ---- strings -------------------------------------------------------------------------
    def ui(self, key: str) -> str:
        """The UI string ``key``."""
        return self.data["ui"][key]

    def fig(self, key: str) -> str:
        """The figure string ``key`` (titles and subtitles of charts)."""
        return self.data["figure"][key]

    # ---- numbers -------------------------------------------------------------------------
    def num(self, x: float, decimals: int = 0) -> str:
        """A number with the language's decimal and thousands separators and a true minus sign."""
        s = f"{abs(x):,.{decimals}f}"
        s = s.replace(",", "\0").replace(".", self.data["decimal"]).replace("\0", self.data["thousands"])
        return "\u2212" + s if x < 0 and round(abs(x), decimals) != 0 else s

    def metres(self, x: float) -> str:
        """An altitude or length in whole metres, e.g. '4 478 m'."""
        return f"{self.num(round(x))}{NBSP}{self.ui('meters')}"

    def gain(self, x: float) -> str:
        """Elevation gain/loss with an explicit sign: +1 555 m, −823 m."""
        sign = "+" if x > 0 else ""
        return f"{sign}{self.metres(x)}"

    def km(self, metres: float, decimals: int = 1) -> str:
        """A distance given in metres, written in kilometres."""
        return f"{self.num(metres / 1000, decimals)}{NBSP}{self.ui('kilometers')}"

    # ---- dates ---------------------------------------------------------------------------
    # Dates are ISO (2025-08-10) in every language; times are 24 h; durations are h:mm.
    def date(self, d: dt.date) -> str:
        """A date in the report's format (ISO in every language)."""
        return d.isoformat()

    def short_date(self, d: dt.date) -> str:
        """A date in tables and on axes (ISO in every language)."""
        return d.isoformat()

    def date_range(self, a: dt.date, b: dt.date) -> str:
        """Two dates joined by an en dash, or one date when they are the same."""
        return self.date(a) if a == b else f"{a.isoformat()} {EN_DASH} {b.isoformat()}"

    def clock(self, t: dt.datetime) -> str:
        """A time of day, 24 h."""
        return t.strftime("%H:%M")

    def duration(self, td: dt.timedelta) -> str:
        """A duration as h:mm."""
        minutes = round(td.total_seconds() / 60)
        return f"{minutes // 60}:{minutes % 60:02d}"

    def hours(self, td: dt.timedelta) -> str:
        """A duration in whole hours with the language's abbreviation."""
        return f"{round(td.total_seconds() / 3600)}{NBSP}{self.ui('hours_short')}"

    # ---- plurals -------------------------------------------------------------------------
    def plural(self, n: int, word: str) -> str:
        """``n`` with the right form of ``word`` (figure keys ``<word>_one``, ``_many``, ``_many_gen``)."""
        f = self.data["figure"]
        if self.code == "lt":
            if n % 10 == 1 and n % 100 != 11:
                return f[f"{word}_one"].format(n=n)
            if n % 10 != 0 and not 11 <= n % 100 <= 19:
                return f[f"{word}_many"].format(n=n)
            return f[f"{word}_many_gen"].format(n=n)
        return (f[f"{word}_one"] if n == 1 else f[f"{word}_many"]).format(n=n)

    def days(self, n: int) -> str:
        """A number of days with the right plural form."""
        return self.plural(n, "days")
